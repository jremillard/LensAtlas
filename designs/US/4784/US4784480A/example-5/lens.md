# Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing

- lens: US4784480A/example-5
- source: US4784480A
- example: Example 5, Table 9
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
- Stop: 0.1084 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.666 | 0.06835 | 1.77250 / 49.6 |  |
| 2 | 1.31117 | 0.00241 | air |  |
| 3 | 0.32199 | 0.09786 | 1.77250 / 49.6 |  |
| 4 | 0.77484 | 0.00668 | air |  |
| 5 | 0.93215 | 0.0241 | 1.66369 / 31.2 |  |
| 6 | 0.23006 | 0.21797 | air |  |
| 7 | -0.39622 | 0.03086 | 1.64991 / 32.9 |  |
| 8 | -0.53656 | 0.00241 | air |  |
| 9 | -5.73982 | 0.0241 | 1.56732 / 42.8 |  |
| 10 | 0.73675 | 0.12578 | 1.71880 / 52.3 |  |
| 11 | -0.64677 | 0.6146337 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.99998981 |  | 0.004 | printed | below the table |
| bf | back focal length |  | 0.6146743 |  | 0.00246 | printed | below the table |
| f_a | focal length of the front group |  | 1.96851 |  | 0.00787 | printed | table |
| f_b | focal length of the rear group |  | 1.1141 |  | 0.00446 | printed | table |
| pupil | distance of the entrance pupil behind surface 1 |  | 0.36425634 |  | 0.00146 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says that the embodiments reach an F-number of 2.0 at an angle of
  view of 54 degrees or more.
- For an object at 25 focal lengths from the film the rear group moves forward by 0.05526.
- The table was read by an AI from the text of the patent and traced before it was taken.
