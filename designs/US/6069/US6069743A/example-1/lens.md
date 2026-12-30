# Zoom lens, 8 elements, 5 to 30 mm, f/2.8 to 4.93

- lens: US6069743A/example-1
- source: US6069743A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5 to 30
- f_number: 2.8 to 4.93
- half_field_deg: 32.835 to 5.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 4
aspheric surfaces. The focal length is 5 to 30 mm at f/2.8 to 4.93, with a half field of 32.835 to
5.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ + C10 r¹⁰ in mm
  at the design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ /
  0.5876 (λ in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5 | 2.8 | 32.835 | 0.9 | 15.066 | 11.283 | 1 | 6.051 | 0.9993664 |
| 2 | 12.27 | 3.79 | 13.655 | 8.796 | 7.19 | 5.408 | 7.042 | 5.864 | 1.008682 |
| 3 | 30 | 4.93 | 5.72 | 15.166 | 0.8 | 0.8 | 13.334 | 4.22 | 0.9869269 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.21213 | 3.3 | 1.6968 / 55.53 | element 1, asphere, diffractive |
| 2 | -174.181 | d2 | air |  |
| 3 | -78.442 | 0.8 | 1.7725 / 49.6 | element 2 |
| 4 | 5.416 | 4.2 | air |  |
| 5 | -16.618 | 2.5 | 1.72151 / 29.23 | element 3 |
| 6 | -10.648 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 5.925 | 3.3 | 1.58913 / 61.14 | element 4, asphere |
| 9 | -40.374 | 0.2 | air |  |
| 10 | 9.321 | 0.7 | 1.84666 / 23.78 | element 5 |
| 11 | 4.658 | d11 | air |  |
| 12 | 9.978 | 1.7 | 1.56384 / 60.67 | element 6, asphere |
| 13 | 50.978 | d13 | air |  |
| 14 | infinity | 2 | 1.54771 / 62.84 | element 7 |
| 15 | infinity | 1 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.84 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1 | 3.96172E-09 | 8.7177E-11 | -4.68555E-13 | -1.55772E-14 |
| 6 | 0 | -2.0351E-04 | -4.9646E-06 | 1.5558E-07 | -9.6828E-09 |
| 8 | 0 | -4.5046E-04 | -1.2743E-05 | 3.2206E-07 | -1.9733E-08 |
| 12 | 0 | -9.0352E-05 | 2.0321E-06 | -3.5207E-07 | 1.7922E-08 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 1 | -5.67606E-04 | -1.57397E-06 | 4.419E-09 | -4.223E-11 | 5.576E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 12.27 | mm | 0.0491 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.00 | mm | 0.03 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.01 | mm | 0.03 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.99 | mm | 0.03 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the grooves as a layer of zero thickness with the index 1001 and the Abbe
  number -3.45 between its surfaces 1 and 2 (ultra-high index method). The layer is left out here:
  the difference of the two faces, times 1000, is the optical path of the grooves on surface 1.
  Surface numbers behind it are one lower than in the patent. Their focal length, 880.89 mm, agrees
  with the printed f_DOE = 880.8926 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
