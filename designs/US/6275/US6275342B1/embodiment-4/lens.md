# Scanner zoom lens with 1 diffractive face, 52.5 to 88.2 mm

- lens: US6275342B1/embodiment-4
- source: US6275342B1
- example: Embodiment 4, table 4 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.5 to 88.2
- f_number: 5.72 to 4.99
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
| 1 | 52.5 | 305.52 | 5.72 | 46.46 | 84.35 |
| 2 | 70.3 | 314.82 | 5.4 | 17.48 | 104.283 |
| 3 | 88.2 | 307.57 | 4.99 | 0.1 | 129.266 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1430 | 7 | 1.6465 / 55.5 | element 1, asphere |
| 2 | 37.43 | 22.72 | air |  |
| 3 | 73.95 | 7 | 1.7521 / 30.6 | element 2, asphere |
| 4 | 147.8 | d4 | air | asphere |
| 5 | 24.47 | 6.4 | 1.5773 / 62.7 | element 3, asphere |
| 6 | -422.16 | 7.79 | air | diffractive, asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 332.23 | 2.5 | 1.755 / 27.6 | element 4 |
| 9 | 32.77 | 3.03 | air | asphere |
| 10 | -44.06 | 7 | 1.5348 / 52.8 | element 5, asphere |
| 11 | -27.25 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.8021E-06 | 6.2592E-11 | -2.4606E-12 | 2.3991E-15 |
| 3 | 0 | -1.8742E-06 | 1.3333E-09 | 7.4561E-13 | -1.1512E-14 |
| 4 | 0 | -1.7743E-06 | 2.0373E-09 | -6.5604E-12 | -2.9096E-15 |
| 5 | 0 | 3.7659E-07 | 5.3809E-09 | -1.1716E-11 | 1.1276E-13 |
| 6 | 0 | 5.0674E-06 | 5.1739E-09 | 0 | 0 |
| 9 | 0 | 1.0614E-05 | 1.179E-08 | -1.356E-10 | 1.6986E-12 |
| 10 | 0 | -6.502E-06 | -7.1499E-08 | 3.7272E-11 | -5.4815E-13 |
| 11 | 0 | -3.2096E-06 | -3.1076E-08 | 7.103E-11 | -6.0033E-13 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 6 | -7.3626E-05 | 2.6775E-07 | -1.9883E-09 | 5.2526E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | table 4 in text.md |
| f_2 | focal length | position 2 | 70.3 | mm | 0.281 | printed | table 4 in text.md |
| f_3 | focal length | position 3 | 88.2 | mm | 0.353 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The radius of surface 1 is printed 333.14, the number of embodiment 3 again. With it the focal
  lengths are 54.0, 67.9 and 80.4 mm, and the distance from the original to the image changes, while
  in all other embodiments it is 500 mm at every position. The radius -1430 was calculated: it gives
  all three printed focal lengths within 0.1 % and the constant 500 mm. It is uncertain by about 5
  %.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.03.
  The distance from the original to the image is then 499.9, 500.1 and 500.5 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
