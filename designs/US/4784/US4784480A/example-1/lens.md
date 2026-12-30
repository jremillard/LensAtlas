# Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing

- lens: US4784480A/example-1
- source: US4784480A
- example: Example 1, Table 1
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
- Stop: 0.1254 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.59198 | 0.08432 | 1.80610 / 40.9 |  |
| 2 | 1.42818 | 0.0025 | air |  |
| 3 | 0.30726 | 0.10557 | 1.60311 / 60.7 |  |
| 4 | 0.84121 | 0.02 | 1.68893 / 31.1 |  |
| 5 | 0.23147 | 0.26411 | air |  |
| 6 | -0.33443 | 0.0225 | 1.67270 / 32.1 |  |
| 7 | -5.3933 | 0.06925 | 1.80610 / 40.9 |  |
| 8 | -0.55177 | 0.0025 | air |  |
| 9 | -35.97 | 0.09752 | 1.77250 / 49.6 |  |
| 10 | -0.63254 | 0.5857575 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.000009 |  | 0.004 | printed | below the table |
| f_a | focal length of the front group |  | 1.7148 |  | 0.00686 | printed | table |
| f_b | focal length of the rear group |  | 1.06965 |  | 0.00428 | printed | table |
| pupil | distance of the entrance pupil behind surface 1 |  | 0.43142386 |  | 0.00173 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says that the embodiments reach an F-number of 2.0 at an angle of
  view of 54 degrees or more.
- For an object at 25 focal lengths from the film the rear group moves forward by 0.06047.
- The patent prints a back focus of 0.52823598. The table gives 0.58576, although all other printed
  values fit. The printed one is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
