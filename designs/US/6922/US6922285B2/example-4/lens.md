# Zoom lens for stereoscopic pictures, 16 elements, 4.14 to 8.29 mm, f/2.1 to 4.1

- lens: US6922285B2/example-4
- source: US6922285B2
- example: Numerical Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.14 to 8.29
- f_number: 2.1 to 4.1
- half_field_deg: 35.6 to 19.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon that takes pictures for the left and the right eye in turn on one sensor. A
fixed negative front group stands before the stop, for each eye one; the zoom groups behind the stop
serve both. 16 elements, all surfaces spherical. This is numerical example 4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d18 | d27 | d29 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.14 | 2.1 | 35.6 | 27.64 | 2.09 | 1.72 | 3.18 | 2.2634 |
| 2 | 8.29 | 4.1 | 19.9 | 3.14 | 9.36 | 18.94 | 3.18 | 2.2608 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.443 | 2.46 | 1.72515 / 29.2 | element 1 |
| 2 | 199.905 | 0.2 | air |  |
| 3 | 23.16 | 0.7 | 1.88300 / 40.8 | element 2 |
| 4 | 9.561 | 4.22 | air |  |
| 5 | 390.216 | 1.2 | 1.78590 / 44.2 | element 3 |
| 6 | 13.449 | 32 | air |  |
| 7 | infinity | 17.6 | 1.51633 / 64.1 | optical-path adjusting block |
| 8 | infinity | 0.1 | air |  |
| 9 | infinity | 6.2 | air | stop |
| 10 | -53.738 | 1.81 | 1.83400 / 37.2 | element 5 |
| 11 | -18.981 | 0.9 | 1.48749 / 70.2 | element 6 |
| 12 | 74.644 | d12 | air |  |
| 13 | -15.815 | 1.53 | 1.51742 / 52.4 | element 7 |
| 14 | -18.161 | 0.2 | air |  |
| 15 | 635.021 | 2.42 | 1.51633 / 64.1 | element 8 |
| 16 | -62.379 | 0.1 | air |  |
| 17 | 75.519 | 3.28 | 1.60311 / 60.6 | element 9 |
| 18 | -218.125 | d18 | air |  |
| 19 | 26.454 | 4.82 | 1.49700 / 81.5 | element 10 |
| 20 | -1733.325 | 1.8 | 1.51633 / 64.1 | element 11 |
| 21 | 42.46 | 0.57 | air |  |
| 22 | 21.703 | 4.37 | 1.49700 / 81.5 | element 12 |
| 23 | -133.805 | 2.52 | air |  |
| 24 | 63.588 | 1 | 1.83400 / 37.4 | element 13 |
| 25 | 12.233 | 6.25 | 1.48749 / 70.2 | element 14 |
| 26 | -15.689 | 0.9 | 1.83400 / 37.4 | element 15 |
| 27 | -85.141 | d27 | air |  |
| 28 | -2658.988 | 1.52 | 1.48749 / 70.2 | element 16 |
| 29 | -55.29 | d29 | air |  |
| 30 | infinity | 0.81 | 1.55000 / 60.0 | plate |
| 31 | infinity | 1.6 | 1.52000 / 69.0 | plate |
| 32 | infinity | 0.57 | 1.55000 / 60.0 | plate |
| 33 | infinity | 20 | 1.58913 / 61.1 | prism block |
| 34 | infinity | 0.8 | 1.51633 / 64.1 | plate |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.14 | mm | 0.0166 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 8.29 | mm | 0.0332 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the camera there are two front groups side by side, for the left and the right eye. Mirrors and
  a prism in front of the stop bring both pictures onto one zoom lens. The table shows one of the
  two ways, drawn straight.
- The patent does not print the distance of the image. The last thickness is calculated: 2.263,
  2.261 mm at the 2 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
