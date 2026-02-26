from machine_motor import MachineMonitor
def test_efficiency_high():
    m = MachineMonitor("M1", 5)
    result = m.calculate_efficiency(100, 10)
    assert result == "Sangat_Baik"
