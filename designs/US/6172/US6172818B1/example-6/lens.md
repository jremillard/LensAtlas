# Scanner zoom lens with 2 diffractive faces, 53.7 to 88.7 mm

- lens: US6172818B1/example-6
- source: US6172818B1
- example: Example 6, table 6 in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.7 to 88.7
- f_number: 5.69 to 4.94
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.02, while the original and
the sensor stay in place, 500 mm apart. 6 lenses are enough, because 2 faces carry a diffraction
grating of fine rings that corrects the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 53.7 | 321.68 | 5.69 | 43.62 | 3.84 | 78.454 |
| 2 | 71.1 | 326.02 | 5.36 | 20.27 | 2.22 | 99.243 |
| 3 | 88.7 | 314.83 | 4.94 | 6.21 | 1.25 | 124.855 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -223.21 | 2.5 | 1.6389 / 46.8 | element 1, asphere |
| 2 | 38.61 | 17.77 | air | asphere |
| 3 | 76.7 | 2.5 | 1.755 / 27.6 | diffractive, element 2 |
| 4 | 182.54 | d4 | air |  |
| 5 | 24.09 | 6.19 | 1.5022 / 68.8 | diffractive, element 3, asphere |
| 6 | -579.95 | 9.6 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 121.29 | 2.5 | 1.62 / 60.3 | element 4, asphere |
| 9 | -351.01 | 1.88 | air |  |
| 10 | -47.66 | 2.5 | 1.6931 / 30.6 | element 5, asphere |
| 11 | 75.52 | d11 | air |  |
| 12 | -130.42 | 7 | 1.744 / 44.7 | element 6 |
| 13 | -52.12 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.4808E-06 | -1.3578E-09 | -9.7559E-13 | -3.8796E-16 |
| 2 | 0 | -1.2028E-06 | -1.1555E-09 | -2.4466E-12 | -5.9662E-15 |
| 5 | 0 | 1.7699E-07 | 2.251E-09 | 0 | 0 |
| 6 | 0 | 5.037E-06 | -5.5928E-12 | -1.4218E-11 | 2.3963E-14 |
| 8 | 0 | -1.9588E-06 | -1.3687E-09 | -7.3932E-11 | 1.6585E-12 |
| 10 | 0 | 5.172E-06 | -2.4589E-10 | -1.0532E-10 | -1.397E-12 |
| 13 | 0 | 9.3675E-06 | 2.1325E-08 | -6.3025E-11 | 2.472E-13 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | 7.6335E-05 | 1.6519E-07 | -5.9487E-10 | 8.3781E-13 |
| 5 | -0.0001286 | -1.0695E-08 | -4.7484E-10 | 2.1844E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.7 | mm | 0.215 | printed | table 6 in text.md |
| f_2 | focal length | position 2 | 71.1 | mm | 0.284 | printed | table 6 in text.md |
| f_3 | focal length | position 3 | 88.7 | mm | 0.355 | printed | table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 500.1, 500.3 and 499.7 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
