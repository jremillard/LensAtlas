# Zoom lens, 7 elements, 35 to 90 mm, f/3.5 to 7.5

- lens: US5243466A/embodiment
- source: US5243466A
- example: Table 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 90
- f_number: 3.5 to 7.5
- half_field_deg: 31.68 to 13.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Industrial Technology Research Institute from the patent "Zoom lens". It has 7
elements and 2 aspheric surfaces. The focal length is 35 to 90 mm at f/3.5 to 7.5, with a half field
of 31.68 to 13.5 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 35 | 3.5 | 31.68 | 12.59 | 8.17 |
| 2 | 56.13 | 5.1 | 21.05 | 6.68 | 27.1 |
| 3 | 90 | 7.5 | 13.5 | 3 | 57.46 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -21.876 | 2.7 | 1.6228 / 57 | element 1 |
| 2 | -12.42 | 1.5 | 1.834 / 37.2 | element 2 |
| 3 | -172.973 | 1.69 | air |  |
| 4 | 21.321 | 2.88 | 1.61272 / 58.7 | element 3 |
| 5 | infinity | 3.46 | air |  |
| 6 | 26.256 | 3.64 | 1.4917 / 57.2 | element 4, asphere |
| 7 | -22.154 | 1 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 3.28 | 1.49831 / 65.1 | element 5 |
| 10 | -21.441 | 0.99 | air |  |
| 11 | -43.003 | 1.5 | 1.7725 / 49.6 | element 6 |
| 12 | 107.695 | 4.23 | air |  |
| 13 | -12.833 | 2 | 1.7725 / 49.6 | element 7 |
| 14 | -52.819 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -5.5128 | 0 | 0 | 0 | 0 |
| 7 | -3.39188 | 1.3928E-05 | -9.107E-09 | 3.2802E-09 | -2.1107E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Table 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.17 | mm | 0.25 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 56.13 | mm | 0.225 | printed | Table 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.1 | mm | 0.25 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | Table 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 57.46 | mm | 0.25 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K1 of surface 6 is printed as "-5.51.28". Read as -5.5128, which brings light on the axis
  together; -51.28 does not.
- Image distances ("f8" in the table) follow within 0.21 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
