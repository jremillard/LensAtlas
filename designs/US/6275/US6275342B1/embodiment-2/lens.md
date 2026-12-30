# Scanner zoom lens with 1 diffractive face, 52.6 to 88.8 mm

- lens: US6275342B1/embodiment-2
- source: US6275342B1
- example: Embodiment 2, table 2 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.6 to 88.8
- f_number: 5.74 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.03, while the original and
the sensor stay in place, 500 mm apart. 5 lenses are enough, because 1 face carries a diffraction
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

| position | focal length | object distance | F-number | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 52.6 | 304.52 | 5.74 | 50.51 | 85.355 |
| 2 | 70.7 | 316.89 | 5.41 | 18.86 | 104.791 |
| 3 | 88.8 | 311.44 | 5 | 0.1 | 129.186 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 834.56 | 5.51 | 1.6465 / 55.5 | element 1, asphere |
| 2 | 37.03 | 21.64 | air |  |
| 3 | 63.87 | 7 | 1.7521 / 30.6 | element 2, asphere |
| 4 | 110.18 | d4 | air | asphere |
| 5 | 24.24 | 6.53 | 1.5773 / 62.7 | element 3, asphere |
| 6 | -197.82 | 5.02 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 87.41 | 2.5 | 1.755 / 27.6 | element 4 |
| 9 | 27.11 | 4.19 | air | asphere |
| 10 | -25.78 | 7 | 1.4914 / 57.8 | element 5, asphere |
| 11 | -21.76 | d11 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.6167E-06 | -2.8926E-10 | -1.4814E-12 | 1.9112E-15 |
| 3 | 0 | -1.0283E-06 | 2.0289E-09 | -5.7797E-13 | -1.526E-14 |
| 4 | 0 | -8.9634E-07 | 2.6372E-09 | -8.5217E-12 | -6.416E-15 |
| 5 | 0 | -2.8087E-06 | -8.3439E-09 | -2.5667E-12 | -6.3915E-14 |
| 9 | 0 | 1.1657E-05 | 1.4268E-08 | -9.0364E-12 | 2.7913E-13 |
| 10 | 0 | -8.6191E-06 | -3.1946E-08 | -1.8753E-11 | 2.7253E-13 |
| 11 | 0 | -1.5793E-06 | -1.098E-08 | 0 | 0 |

| surface | C2 |
|---|---|
| 11 | -8.9574E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.6 | mm | 0.21 | printed | table 2 in text.md |
| f_2 | focal length | position 2 | 70.7 | mm | 0.283 | printed | table 2 in text.md |
| f_3 | focal length | position 3 | 88.8 | mm | 0.355 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.03.
  The distance from the original to the image is then 499.9, 500.0 and 500.2 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
