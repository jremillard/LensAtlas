# Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing

- lens: US4784480A/example-3
- source: US4784480A
- example: Example 3, Table 5
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.0
- half_field_deg: 27
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for a compact camera with an automatic focus. The lenses stand in two positive
groups. The front group stays with the shutter, and only the light rear group moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The focal length is 1. The unit is the focal length; mm are used here.

## System

- Object at infinity.
- Stop: 0.1205 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5564 | 0.09565 | 1.80610 / 40.9 |  |
| 2 | 1.40537 | 0.00241 | air |  |
| 3 | 0.30764 | 0.09779 | 1.65844 / 50.9 |  |
| 4 | 0.72123 | 0.00376 | air |  |
| 5 | 0.78664 | 0.0241 | 1.76182 / 26.6 |  |
| 6 | 0.22933 | 0.24161 | air |  |
| 7 | -0.33772 | 0.04034 | 1.68893 / 31.1 |  |
| 8 | -0.42778 | 0.00241 | air |  |
| 9 | -3.18394 | 0.0241 | 1.56732 / 42.8 |  |
| 10 | 0.831 | 0.11878 | 1.74320 / 49.4 |  |
| 11 | -0.65939 | 0.5410168 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0000041 |  | 0.004 | printed | below the table |
| f_a | focal length of the front group |  | 1.69184 |  | 0.00677 | printed | table |
| f_b | focal length of the rear group |  | 1.10828 |  | 0.00443 | printed | table |
| pupil | distance of the entrance pupil behind surface 1 |  | 0.45027373 |  | 0.0018 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says that the embodiments reach an F-number of 2.0 at an angle of
  view of 54 degrees or more.
- For an object at 25 focal lengths from the film the rear group moves forward by 0.06145.
- The patent prints a back focus of 0.51693805. The table gives 0.54102, although all other printed
  values fit. The printed one is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
