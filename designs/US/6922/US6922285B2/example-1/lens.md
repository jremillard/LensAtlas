# Zoom lens for stereoscopic pictures, 15 elements, 4.15 to 8.29 mm, f/2.1 to 4.1

- lens: US6922285B2/example-1
- source: US6922285B2
- example: Numerical Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.15 to 8.29
- f_number: 2.1 to 4.1
- half_field_deg: 35.9 to 20
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon that takes pictures for the left and the right eye in turn on one sensor. A
fixed negative front group stands before the stop, for each eye one; the zoom groups behind the stop
serve both. 15 elements, all surfaces spherical. This is numerical example 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 | d25 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.15 | 2.1 | 35.9 | 24.8 | 1 | 1.77 | 3.2 | 2.2246 |
| 2 | 8.29 | 4.1 | 20 | 3.37 | 3.55 | 20.66 | 3.2 | 2.2036 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.689 | 4.29 | 1.72151 / 29.2 | element 1 |
| 2 | 255.382 | 0.2 | air |  |
| 3 | 21.848 | 0.7 | 1.88300 / 40.8 | element 2 |
| 4 | 8.918 | 3.63 | air |  |
| 5 | -305.287 | 1.2 | 1.78590 / 44.2 | element 3 |
| 6 | 12.598 | 43 | air |  |
| 7 | infinity | 6.2 | air | stop |
| 8 | -55.286 | 1.91 | 1.83400 / 37.2 | element 4 |
| 9 | -19.101 | 0.9 | 1.48749 / 70.2 | element 5 |
| 10 | 72.501 | d10 | air |  |
| 11 | -16.092 | 1.53 | 1.51742 / 52.4 | element 6 |
| 12 | -18.204 | 0.2 | air |  |
| 13 | -1132.196 | 2.17 | 1.51633 / 64.1 | element 7 |
| 14 | -67.789 | 0.1 | air |  |
| 15 | 58.916 | 2.71 | 1.60311 / 60.6 | element 8 |
| 16 | -272.267 | d16 | air |  |
| 17 | 25.146 | 6.14 | 1.49700 / 81.5 | element 9 |
| 18 | -59.634 | 1.8 | 1.52249 / 59.8 | element 10 |
| 19 | 45.773 | 0.18 | air |  |
| 20 | 21.957 | 4.09 | 1.49700 / 81.5 | element 11 |
| 21 | -249.783 | 3.19 | air |  |
| 22 | 46.875 | 1 | 1.83400 / 37.4 | element 12 |
| 23 | 10.913 | 5.69 | 1.48749 / 70.2 | element 13 |
| 24 | -15.645 | 0.9 | 1.83400 / 37.4 | element 14 |
| 25 | -151.415 | d25 | air |  |
| 26 | 276.664 | 1.48 | 1.48749 / 70.2 | element 15 |
| 27 | -67.128 | d27 | air |  |
| 28 | infinity | 0.81 | 1.55000 / 60.0 | plate |
| 29 | infinity | 1.6 | 1.52000 / 69.0 | plate |
| 30 | infinity | 0.57 | 1.55000 / 60.0 | plate |
| 31 | infinity | 20 | 1.58913 / 61.1 | prism block |
| 32 | infinity | 0.8 | 1.51633 / 64.1 | plate |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.15 | mm | 0.0166 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 8.29 | mm | 0.0332 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- In the camera there are two front groups side by side, for the left and the right eye. Mirrors and
  a prism in front of the stop bring both pictures onto one zoom lens. The table shows one of the
  two ways, drawn straight.
- The patent does not print the distance of the image. The last thickness is calculated: 2.225,
  2.204 mm at the 2 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
