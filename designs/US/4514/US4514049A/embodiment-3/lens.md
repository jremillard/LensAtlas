# Zoom lens for a copying machine, 6 elements, 324.02 to 343.67 mm, f/11.2

- lens: US4514049A/embodiment-3
- source: US4514049A
- example: Third embodiment, in text.md
- type: copying lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 324.02 to 343.67
- f_number: 11.2
- half_field_deg: 14.8 to 17.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical for a copying machine, for copies from 0.615 to 1.414 times the
size of the original. 6 elements, all surfaces spherical. The rear half mirrors the front half.
Elements 3 and 4 move inside the lens, and the whole lens moves between original and copy.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | F-number | half field (deg) | d4 | d6 | d7 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 333.49 | 505.0585 | -1.414 | 11.2 | 14.8 | 12.794 | 7.101 | 8.481 | 11.414 | 745.4334 |
| 2 | 343.67 | 625.2476 | -1 | 11.2 | 17.1 | 10.38 | 9.515 | 9.515 | 10.38 | 625.2476 |
| 3 | 340.44 | 695.1424 | -0.824 | 11.2 | 19.3 | 9.879 | 10.016 | 7.932 | 11.963 | 555.359 |
| 4 | 324.02 | 792.6149 | -0.615 | 11.2 | 17.4 | 12.702 | 7.193 | 5.04 | 14.855 | 457.8867 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.353 | 12.713 | 1.60311 / 60.7 | element 1 |
| 2 | 215.135 | 20.758 | air |  |
| 3 | -153.704 | 4.111 | 1.60342 / 38.0 | element 2 |
| 4 | 232.473 | d4 | air |  |
| 5 | -627.611 | 8.2 | 1.81550 / 44.4 | element 3 |
| 6 | -125.154 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 125.154 | 8.2 | 1.81550 / 44.4 | element 4 |
| 9 | 627.611 | d9 | air |  |
| 10 | -232.473 | 4.111 | 1.60342 / 38.0 | element 5 |
| 11 | 153.704 | 20.758 | air |  |
| 12 | -215.135 | 12.713 | 1.60311 / 60.7 | element 6 |
| 13 | -119.353 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 333.49 | mm | 1.334 | printed | lens table of Third embodiment in text.md |
| f_2 | focal length | position 2 | 343.67 | mm | 1.3747 | printed | lens table of Third embodiment in text.md |
| f_3 | focal length | position 3 | 340.44 | mm | 1.3618 | printed | lens table of Third embodiment in text.md |
| f_4 | focal length | position 4 | 324.02 | mm | 1.2961 | printed | lens table of Third embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the object distance. It is calculated from the printed magnification.
  The distance from the original to the copy then is 1421.64, 1421.64, 1421.65, 1421.65 mm, the same
  at all four positions, which proves the table.
- The patent calls the F-number of 11.2 the "effective F-number".
- The table was read by an AI from the text of the patent and traced before it was taken.
