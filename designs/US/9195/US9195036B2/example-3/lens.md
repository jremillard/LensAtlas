# Zoom lens, 16 elements, 7.72 to 116.36 mm, f/1.64 to 1.92

- lens: US9195036B2/example-3
- source: US9195036B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.72 to 116.36
- f_number: 1.64 to 1.92
- half_field_deg: 31.42 to 2.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera, and portable information
device". It has 16 elements with spherical surfaces and a diffractive one. The focal length is 7.72
to 116.36 mm at f/1.64 to 1.92, with a half field of 31.42 to 2.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Diffractive surface: the table with C2, C4 gives the added path difference C2 r² + C4 r⁴ + … in
  mm, with r in mm, at the design wavelength. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d15 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.72 | 1.64 | 31.42 | 1.5 | 53.5369 | 2.597 | 1.029176 |
| 2 | 29.99 | 1.64 | 8.08 | 37.4928 | 12.0768 | 8.0642 | 1.012771 |
| 3 | 116.36 | 1.92 | 2.1 | 54.0739 | 2.5597 | 1 | 1.094838 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 135.17 | 2.5 | 1.738 / 32.26 | element 1 |
| 2 | 52.969 | 14.14 | 1.6516 / 58.55 | element 2, diffractive |
| 3 | -512.065 | 0.5 | air |  |
| 4 | 54.857 | 7.05 | 1.497 / 81.54 | element 3 |
| 5 | 225.97 | d5 | air |  |
| 6 | 827.259 | 1.2 | 1.90366 / 31.31 | element 4 |
| 7 | 18.437 | 5 | air |  |
| 8 | -104.271 | 1.2 | 1.67003 / 47.23 | element 5 |
| 9 | 17.709 | 3.73 | 1.92286 / 18.9 | element 6 |
| 10 | 150.386 | 2.29 | air |  |
| 11 | -32.639 | 1.2 | 1.83481 / 42.72 | element 7 |
| 12 | -72.128 | d12 | air |  |
| 13 | -30.825 | 1.2 | 1.834 / 37.16 | element 8 |
| 14 | 40.91 | 2.18 | 1.92286 / 18.9 | element 9 |
| 15 | -1193.406 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | -6057.603 | 3.35 | 1.6935 / 53.2 | element 10 |
| 20 | -29.936 | 0.5 | air |  |
| 21 | 59.682 | 3.57 | 1.497 / 81.54 | element 11 |
| 22 | -46.083 | 0.5 | air |  |
| 23 | 26.178 | 4.98 | 1.497 / 81.54 | element 12 |
| 24 | -27.14 | 1.2 | 1.84666 / 23.78 | element 13 |
| 25 | 55.682 | 0.5 | air |  |
| 26 | 16 | 2.85 | 1.6727 / 32.1 | element 14 |
| 27 | 32.744 | 10.38 | air |  |
| 28 | 16.462 | 1.2 | 1.83481 / 42.72 | element 15 |
| 29 | 9.175 | 2.02 | air |  |
| 30 | 24.401 | 2.53 | 1.58267 / 46.42 | element 16 |
| 31 | -35.047 | 11.1 | air |  |
| 32 | infinity | 2.7 | 1.49782 / 67 |  |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

Diffractive surface:

| surface | C2 | C4 |
|---|---|---|
| 2 | -4.45671E-05 | 1.24359E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.72 | mm | 0.0309 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 29.99 | mm | 0.12 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 116.36 | mm | 0.465 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
- The diffractive surface has power. A calculation that leaves it out gives other values for `f_2`,
  `f_3`.
