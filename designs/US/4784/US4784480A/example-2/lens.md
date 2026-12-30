# Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing

- lens: US4784480A/example-2
- source: US4784480A
- example: Example 2, Table 3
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
- Stop: 0.1241 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.58828 | 0.08629 | 1.80610 / 40.9 |  |
| 2 | 1.42115 | 0.0025 | air |  |
| 3 | 0.30421 | 0.10346 | 1.60311 / 60.7 |  |
| 4 | 0.854 | 0.00065 | air |  |
| 5 | 0.84111 | 0.02 | 1.68893 / 31.1 |  |
| 6 | 0.2286 | 0.27228 | air |  |
| 7 | -0.32874 | 0.0225 | 1.67270 / 32.1 |  |
| 8 | -6.92733 | 0.07435 | 1.80610 / 40.9 |  |
| 9 | -0.53667 | 0.0025 | air |  |
| 10 | -25.61956 | 0.09827 | 1.77250 / 49.6 |  |
| 11 | -0.6383 | 0.5780769 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0000102 |  | 0.004 | printed | below the table |
| bf | back focal length |  | 0.5780769 |  | 0.00231 | printed | below the table |
| f_a | focal length of the front group |  | 1.69679 |  | 0.00679 | printed | table |
| f_b | focal length of the rear group |  | 1.05495 |  | 0.00422 | printed | table |
| pupil | distance of the entrance pupil behind surface 1 |  | 0.43083668 |  | 0.00172 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says that the embodiments reach an F-number of 2.0 at an angle of
  view of 54 degrees or more.
- For an object at 25 focal lengths from the film the rear group moves forward by 0.06092.
- The table was read by an AI from the text of the patent and traced before it was taken.
