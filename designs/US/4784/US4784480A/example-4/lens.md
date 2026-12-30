# Fast compact camera lens of moderate wide angle, F/2, the rear group moves for focusing

- lens: US4784480A/example-4
- source: US4784480A
- example: Example 4, Table 7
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
- Stop: 0.1205 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.57993 | 0.09311 | 1.77250 / 49.6 |  |
| 2 | 1.46329 | 0.00241 | air |  |
| 3 | 0.31778 | 0.11783 | 1.65844 / 50.9 |  |
| 4 | 1.74457 | 0.0241 | 1.69895 / 30.1 |  |
| 5 | 0.23206 | 0.2612 | air |  |
| 6 | -0.27581 | 0.04072 | 1.69895 / 30.1 |  |
| 7 | -0.32354 | 0.00482 | air |  |
| 8 | -4.75249 | 0.0241 | 1.56732 / 42.8 |  |
| 9 | 0.78693 | 0.12434 | 1.73500 / 49.8 |  |
| 10 | -0.83478 | 0.4729767 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0000011 |  | 0.004 | printed | below the table |
| f_a | focal length of the front group |  | 1.4367 |  | 0.00575 | printed | table |
| f_b | focal length of the rear group |  | 1.23916 |  | 0.00496 | printed | table |
| pupil | distance of the entrance pupil behind surface 1 |  | 0.47804431 |  | 0.00191 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number and field: the text says that the embodiments reach an F-number of 2.0 at an angle of
  view of 54 degrees or more.
- For an object at 25 focal lengths from the film the rear group moves forward by 0.07465.
- The table gives the space behind surface 7 as 0.0482. With 0.00482 the focal lengths of the whole
  lens and of the rear group fit to five digits, so this value is used.
- The patent prints a back focus of 0.44892032. The table gives 0.47298, although all other printed
  values fit. The printed one is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
