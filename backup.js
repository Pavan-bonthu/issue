document.getElementById('searchButton').addEventListener('click', searchEmployee);

async function searchEmployee() {
  const query = document.getElementById('searchInput').value.trim();
  if (!query) {
    alert('Please enter a name or Employee ID');
    return;
  }

  try {
    const response = await fetch(`http://127.0.0.1:5000/search?query=${encodeURIComponent(query)}`);
    const data = await response.json();

    if (!data.found) {
      alert(data.message);
      document.getElementById('employeeDetails').classList.add('hidden');
      return;
    }

    // Update the UI with employee details
    document.getElementById('empName').textContent = data.Name;
    document.getElementById('empId').textContent = data.EmployeeID;
    document.getElementById('empDept').textContent = data.Department;
    document.getElementById('empEmail').textContent = data.Email;

    if (data.Issued && data.Issued.toLowerCase() === 'yes') {
      document.getElementById('empStatus').textContent = 'Issued';
      document.getElementById('empStatus').className = 'status-tag issued';
      document.getElementById('issueButton').disabled = true;
      document.getElementById('issueButton').textContent = 'Gift Issued ✅';
    } else {
      document.getElementById('empStatus').textContent = 'Not Issued';
      document.getElementById('empStatus').className = 'status-tag not-issued';
      document.getElementById('issueButton').disabled = false;
      document.getElementById('issueButton').textContent = 'Mark as Issued';
    }

    document.getElementById('employeeDetails').classList.remove('hidden');

  } catch (error) {
    alert('Error fetching employee details.');
    console.error(error);
  }
}


