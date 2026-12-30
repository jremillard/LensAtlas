# Zoom lens, 15 elements, 36.22 to 101.307 mm, f/4.1

- lens: US4506958A/embodiment-2
- source: US4506958A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 101.307
- f_number: 4.1
- half_field_deg: 31 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 15
elements with spherical surfaces only. The focal length is 36.22 to 101.307 mm at f/4.1, with a half
field of 31 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d14 | d28 | half field (deg) |
|---|---|---|---|---|---|---|---|
| 1 | 36.22 | 4.1 | 1.531 | 6.82 | 10.418 | 49.4769 | 31 |
| 2 | 60.612 | 4.1 | 16.459 | 1.522 | 7.707 | 57.39644 | not given |
| 3 | 101.307 | 4.1 | 27.537 | 0.25 | 0.6 | 65.84659 | 12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 325.502 | 2.5 | 1.81379 / 35.4 | element 1 |
| 2 | 50.724 | 9 | 1.51633 / 63.96 | element 2 |
| 3 | -85.321 | 0.1 | air |  |
| 4 | 35.934 | 5.2 | 1.834 / 40.62 | element 3 |
| 5 | 56.505 | d5 | air |  |
| 6 | 65.784 | 1.5 | 1.834 / 47.72 | element 4 |
| 7 | 16.446 | 3.2 | air |  |
| 8 | -93.764 | 3.6 | 1.48749 / 46.35 | element 5 |
| 9 | -44.124 | 1 | 1.83481 / 46.83 | element 6 |
| 10 | -77.685 | 2.8 | air |  |
| 11 | -18.935 | 1 | 1.66259 / 61.89 | element 7 |
| 12 | 27.1 | 3 | 1.83481 / 36.61 | element 8 |
| 13 | -45.231 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 28.716 | 5.14 | 1.48749 / 70.15 | element 9 |
| 16 | -161.54 | 2.3 | air |  |
| 17 | 558.626 | 3.3 | 1.56873 / 68.78 | element 10 |
| 18 | -64.622 | 0.11 | air |  |
| 19 | 92.049 | 3 | 1.63306 / 63.26 | element 11 |
| 20 | -137.918 | 4.25 | air |  |
| 21 | -24.097 | 2 | 1.82889 / 20.34 | element 12 |
| 22 | -42.366 | 0.2 | air |  |
| 23 | 100.979 | 8.16 | 1.83641 / 31.52 | element 13 |
| 24 | 30.921 | 3.47 | air |  |
| 25 | 345.629 | 4 | 1.62026 / 59.37 | element 14 |
| 26 | -56.495 | 0.1 | air |  |
| 27 | 63.594 | 5.08 | 1.56873 / 57.74 | element 15 |
| 28 | -291.508 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.145 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 101.307 | mm | 0.405 | printed | Embodiment 2 in text.md |
| f_g1 | focal length of group 1 |  | 80.018 | mm | 0.32 | printed | Embodiment 2 in text.md |
| f_g2 | focal length of group 2 |  | -20.157 | mm | 0.0806 | printed | Embodiment 2 in text.md |
| f_g3 | focal length of group 3 |  | 35.169 | mm | 0.141 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half fields are half of the printed full angles of about 62 and 24 degrees for the whole zoom
  range. The text says that these focal lengths are for 35 mm film.
- The table was read by an AI from the text of the patent and traced before it was taken.
- Corrected on 2026-12-30: the Abbe number of surface 2 is 63.96, not 68.96. The patent prints
  68.96. The other lenses of this patent print 63.96 for the same index. Of 2331 patents in
  LensAtlas with this index, 2326 print an Abbe number within 0.25 of 63.96.
