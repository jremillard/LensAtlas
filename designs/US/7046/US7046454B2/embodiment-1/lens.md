# Zoom lens, 8 elements, 2.49 to 5.68 mm, f/0.95 to 1.53

- lens: US7046454B2/embodiment-1
- source: US7046454B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 2.49 to 5.68
- f_number: 0.95 to 1.53
- half_field_deg: 57 to 23
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Two-group zoom lens". It has 8 elements and 2
aspheric surfaces. The focal length is 2.49 to 5.68 mm at f/0.95 to 1.53, with a half field of 57 to
23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d8 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 2.49 | 0.95 | 57 | 9.93 | 5.48 | 2 | 1.316386 |
| 2 | 5.68 | 1.53 | 23 | 2.1 | 0.88 | 6.6 | 1.319477 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.912 | 0.75 | 1.6968 / 55.5 | element 1 |
| 2 | 7.724 | 0.5 | air |  |
| 3 | 9.596 | 0.8 | 1.69895 / 30.1 | element 2 |
| 4 | 5.536 | 3.557 | air |  |
| 5 | -10.5 | 0.64 | 1.497 / 81.6 | element 3 |
| 6 | 9.821 | 2.58 | 1.84666 / 23.8 | element 4 |
| 7 | 64.005 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 10.978 | 2.899 | 1.72916 / 54.7 | element 5 |
| 10 | 74.972 | 0.485 | air |  |
| 11 | 8.228 | 4.609 | 1.497 / 81.6 | element 6 |
| 12 | -17.962 | 0.65 | 1.84666 / 23.8 | element 7 |
| 13 | 9.189 | 0.258 | air |  |
| 14 | 7.274 | 4.356 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -11.868 | d15 | air | asphere |
| 16 | infinity | 3.32 | 1.51633 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 14 | -1.3119479 | -1.218642E-03 | 7.246816E-04 | -6.302984E-04 | 7.570227E-05 | 1.189115E-05 | -3.57437E-06 | -2.590567E-07 | 5.2842E-08 |
| 15 | -3.2183366 | -1.553495E-03 | 1.292285E-03 | -5.186717E-04 | 3.768057E-05 | 3.353471E-06 | 1.270727E-07 | -1.234525E-07 | -1.419697E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.49 | mm | 0.00996 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 5.68 | mm | 0.0227 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
