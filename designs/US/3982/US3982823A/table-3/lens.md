# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US3982823A/table-3
- source: US3982823A
- example: Table 3 (Example 2) in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Retrofocus wide-angle objective lens system
of large relative aperture". It has 9 elements with spherical surfaces only. The focal length is 1
mm at f/2.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0535 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4927 | 0.0563 | 1.66672 / 48.32 | element 1 |
| 2 | 0.7418 | 0.1336 | air |  |
| 3 | 1.4464 | 0.1542 | 1.62041 / 60.27 | element 2 |
| 4 | 27.1473 | 0.0704 | air |  |
| 5 | 1.1989 | 0.0423 | 1.6779 / 55.33 | element 3 |
| 6 | 0.4236 | 0.2714 | air |  |
| 7 | 1.2905 | 0.0648 | 1.80518 / 25.43 | element 4 |
| 8 | 34.2692 | 0.0423 | air |  |
| 9 | 24.0238 | 0.3358 | 1.58913 / 61.11 | element 5 |
| 10 | -0.7445 | 0.107 | air |  |
| 11 | -0.9866 | 0.2268 | 1.6727 / 32.1 | element 6 |
| 12 | 1.682 | 0.0507 | air |  |
| 13 | -1.1886 | 0.0338 | 1.80518 / 25.43 | element 7 |
| 14 | 3.9876 | 0.1183 | 1.7725 / 49.57 | element 8 |
| 15 | -0.7141 | 0.0042 | air |  |
| 16 | 8.6313 | 0.0901 | 1.7725 / 49.57 | element 9 |
| 17 | -1.472 | 1.446 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 3 (Example 2) in text.md |
| bf | paraxial focus from the last surface |  | 1.446 | mm | 0.006 | printed | Table 3 (Example 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies between components V and VI; its exact place in this space is not
  printed.
- Radius r14 is printed as -3.9876. Used: +3.9876. The aberration table of the patent (Petzval term
  -0.0026 of surface 14) needs a positive radius, and with it the focal length and the back focus
  agree with the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
