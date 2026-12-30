# Scanner zoom lens with 2 diffractive faces, 53.4 to 88 mm

- lens: US6275342B1/embodiment-5
- source: US6275342B1
- example: Embodiment 5, table 5 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53.4 to 88
- f_number: 5.7 to 5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.03, while the original and
the sensor stay in place, 500 mm apart. 5 lenses are enough, because 2 faces carry a diffraction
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
| 1 | 53.4 | 318.64 | 5.7 | 36.22 | 86.26 |
| 2 | 70.5 | 319.45 | 5.4 | 14.66 | 107.103 |
| 3 | 88 | 306.89 | 5 | 1.29 | 133.143 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 190.45 | 2.5 | 1.6465 / 55.5 | element 1, asphere |
| 2 | 28.15 | 21.3 | air |  |
| 3 | 88.57 | 7 | 1.7521 / 30.6 | element 2, asphere |
| 4 | 212.32 | d4 | air | diffractive, asphere |
| 5 | 24.65 | 6.92 | 1.5773 / 62.7 | element 3, asphere |
| 6 | -10091.24 | 8.9 | air | diffractive, asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | -511.56 | 2.5 | 1.755 / 27.6 | element 4 |
| 9 | 41.9 | 2.5 | air | asphere |
| 10 | -62.45 | 7 | 1.5348 / 52.8 | element 5, asphere |
| 11 | -29.39 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.2533E-06 | -2.0399E-10 | -4.0879E-12 | 4.3439E-15 |
| 3 | 0 | -1.2452E-06 | 3.0468E-09 | 1.0606E-11 | -5.0086E-15 |
| 4 | 0 | -1.9382E-06 | 2.2509E-09 | 6.9643E-12 | 0 |
| 5 | 0 | 1.2971E-06 | 6.1488E-09 | -9.7054E-12 | 1.0659E-13 |
| 6 | 0 | 5.2727E-06 | 4.7707E-09 | 0 | 0 |
| 9 | 0 | 1.0992E-05 | 1.544E-08 | -8.9188E-11 | 1.5634E-12 |
| 10 | 0 | -7.8789E-06 | -6.3244E-08 | 6.8784E-11 | -6.1473E-13 |
| 11 | 0 | -3.9588E-06 | -3.4847E-08 | 1.16E-10 | -9.5601E-13 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 4 | 6.3663E-05 | -1.3828E-07 | 1.6382E-10 | -8.8514E-13 |
| 6 | -0.00014052 | 3.8634E-07 | -2.0246E-09 | 5.3054E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.4 | mm | 0.214 | printed | table 5 in text.md |
| f_2 | focal length | position 2 | 70.5 | mm | 0.282 | printed | table 5 in text.md |
| f_3 | focal length | position 3 | 88 | mm | 0.352 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The exponent of B2 of surface 6 is damaged in the text ("3.8634 x -7") and read as 10^-7.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.03.
  The distance from the original to the image is then 499.8, 499.9 and 500.0 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
