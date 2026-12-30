# Zoom lens for stereoscopic pictures, 16 elements, 4.19 to 8.38 mm, f/2.1 to 4.2

- lens: US6922285B2/example-3
- source: US6922285B2
- example: Numerical Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.19 to 8.38
- f_number: 2.1 to 4.2
- half_field_deg: 35.6 to 19.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon that takes pictures for the left and the right eye in turn on one sensor. A
fixed negative front group stands before the stop, for each eye one; the zoom groups behind the stop
serve both. 16 elements, all surfaces spherical. This is numerical example 3.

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
| 1 | 4.19 | 2.1 | 35.6 | 29.39 | 4.65 | 1.84 | 3.18 | 2.2475 |
| 2 | 8.38 | 4.2 | 19.9 | 3.04 | 14.1 | 18.74 | 3.18 | 2.2418 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.27 | 2.37 | 1.72515 / 29.2 | element 1 |
| 2 | 330.486 | 0.2 | air |  |
| 3 | 21.431 | 0.7 | 1.88300 / 40.8 | element 2 |
| 4 | 10.91 | 6.22 | air |  |
| 5 | -1085.209 | 1.2 | 1.78590 / 44.2 | element 3 |
| 6 | 13.449 | 33 | air |  |
| 7 | infinity | 18 | 1.60311 / 60.6 | optical-path adjusting block |
| 8 | infinity | 0.75 | air |  |
| 9 | infinity | 6.2 | air | stop |
| 10 | -50.226 | 1.78 | 1.83400 / 37.2 | element 5 |
| 11 | -19.098 | 0.9 | 1.48749 / 70.2 | element 6 |
| 12 | 94.439 | d12 | air |  |
| 13 | -15.879 | 1.53 | 1.51742 / 52.4 | element 7 |
| 14 | -18.029 | 0.2 | air |  |
| 15 | 628.911 | 2.46 | 1.51633 / 64.1 | element 8 |
| 16 | -60.908 | 0.2 | air |  |
| 17 | 86.213 | 2.43 | 1.60311 / 60.6 | element 9 |
| 18 | -218.347 | d18 | air |  |
| 19 | 27.393 | 4.97 | 1.49700 / 81.5 | element 10 |
| 20 | 91.863 | 1.8 | 1.58476 / 62.3 | element 11 |
| 21 | 47.174 | 0.3 | air |  |
| 22 | 21.329 | 4.5 | 1.49700 / 81.5 | element 12 |
| 23 | -151.684 | 2.21 | air |  |
| 24 | 60.501 | 1 | 1.83400 / 37.4 | element 13 |
| 25 | 12.182 | 6.01 | 1.48749 / 70.2 | element 14 |
| 26 | -16.707 | 0.9 | 1.83400 / 37.4 | element 15 |
| 27 | -101.409 | d27 | air |  |
| 28 | -286.374 | 1.55 | 1.48749 / 70.2 | element 16 |
| 29 | -45.71 | d29 | air |  |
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
| f_1 | focal length | position 1 | 4.19 | mm | 0.0168 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 8.38 | mm | 0.0335 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The head of the table prints 8.30 mm for the longest focal length, the list of the variable spaces
  8.38 mm. The table gives 8.39 mm, so 8.38 is used.
- In the camera there are two front groups side by side, for the left and the right eye. Mirrors and
  a prism in front of the stop bring both pictures onto one zoom lens. The table shows one of the
  two ways, drawn straight.
- The patent does not print the distance of the image. The last thickness is calculated: 2.248,
  2.242 mm at the 2 positions. It stays the same, which supports the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
