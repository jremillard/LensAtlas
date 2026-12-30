# Scanner zoom lens with 2 diffractive faces, 54.3 to 90.5 mm

- lens: US6172818B1/example-3
- source: US6172818B1
- example: Example 3, table 3 in text.md
- type: document scanner lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 54.3 to 90.5
- f_number: 4.95 to 4.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.02, while the original and
the sensor stay in place, 500 mm apart. 7 lenses are enough, because 2 faces carry a diffraction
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 54.3 | 318.27 | 4.95 | 48.29 | 0.24 | 71.635 |
| 2 | 72.4 | 328.93 | 4.66 | 18.51 | 1.33 | 89.787 |
| 3 | 90.5 | 322.31 | 4.28 | 0.33 | 1.91 | 113.383 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.89 | 2.5 | 1.62 / 60.3 | element 1, asphere |
| 2 | 32.05 | 16.03 | air | diffractive, asphere |
| 3 | 40.63 | 2.94 | 1.7225 / 29.6 | element 2, asphere |
| 4 | 53.09 | d4 | air |  |
| 5 | 29.7 | 6.83 | 1.5168 / 67.4 | element 3 |
| 6 | -1503.16 | 5.36 | air |  |
| 7 | 34.28 | 7 | 1.662 / 53.2 | element 4, asphere |
| 8 | 83.45 | 1.12 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | -2107.7 | 2.5 | 1.7003 / 30.2 | element 5 |
| 11 | 22.06 | 7.6 | air | asphere |
| 12 | 278.29 | 2.5 | 1.744 / 44.7 | element 6 |
| 13 | -159.37 | d13 | air |  |
| 14 | -80.52 | 7 | 1.7218 / 46.6 | diffractive, element 7, asphere |
| 15 | -44.21 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.2653E-07 | -1.2009E-10 | 2.2074E-13 | 1.9142E-16 |
| 2 | 0 | -1.3513E-06 | -1.5996E-09 | 0 | 0 |
| 3 | 0 | -3.0025E-07 | 2.8603E-10 | -7.8654E-13 | 6.9422E-16 |
| 7 | 0 | -4.4607E-06 | -1.0445E-08 | -1.4964E-11 | 1.1674E-14 |
| 11 | 0 | 1.6154E-06 | -9.2014E-09 | 4.218E-11 | 1.0828E-13 |
| 14 | 0 | 2.7941E-06 | 1.344E-08 | 0 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | 7.4037E-06 | -6.5046E-08 | 1.7972E-10 | -2.5108E-13 |
| 14 | -0.00011409 | -1.4185E-07 | 3.7727E-09 | -1.875E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 54.3 | mm | 0.217 | printed | table 3 in text.md |
| f_2 | focal length | position 2 | 72.4 | mm | 0.29 | printed | table 3 in text.md |
| f_3 | focal length | position 3 | 90.5 | mm | 0.362 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 499.9, 500.0 and 499.4 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
