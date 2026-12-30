# Scanner zoom lens with 2 diffractive faces, 52.7 to 90 mm

- lens: US6172818B1/example-5
- source: US6172818B1
- example: Example 5, table 5 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.7 to 90
- f_number: 5.78 to 5.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta for copiers and scanners from the patent "Zoom lens system". It reads an
original 0.3 m away at three magnifications, -1/6.05, -1/4.28 and -1/3.02, while the original and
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 52.7 | 301.49 | 5.78 | 61.45 | 2.68 | 88.86 |
| 2 | 71.5 | 320.61 | 5.47 | 22.87 | 5.71 | 105.487 |
| 3 | 90 | 317.67 | 5.07 | 0.4 | 8.52 | 127.47 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 182.67 | 2.5 | 1.487 / 70.4 | element 1 |
| 2 | 30.07 | 22.38 | air | asphere |
| 3 | 84.32 | 2.91 | 1.6303 / 45.4 | diffractive, element 2, asphere |
| 4 | 182.41 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 21.6 | 7 | 1.588 / 51.6 | element 3, asphere |
| 7 | -226.95 | 1.58 | air |  |
| 8 | 77 | 2.5 | 1.755 / 27.6 | element 4 |
| 9 | 24.04 | d9 | air | asphere |
| 10 | -22.34 | 7 | 1.487 / 70.4 | diffractive, element 5, asphere |
| 11 | -20.78 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.5026E-06 | -9.1056E-10 | -6.118E-13 | -3.0338E-15 |
| 3 | 0 | 8.8997E-07 | 8.068E-10 | 0 | 0 |
| 6 | 0 | -1.0376E-06 | -8.5506E-09 | -4.9843E-12 | -1.0792E-13 |
| 9 | 0 | 1.549E-05 | 2.4855E-08 | 1.2022E-10 | -3.9965E-13 |
| 10 | 0 | -2.0973E-06 | -2.192E-08 | 0 | 0 |
| 11 | 0 | 3.4325E-06 | 4.5686E-09 | -6.1717E-11 | 4.3116E-13 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 3 | 5.0649E-05 | -5.3271E-08 | 2.3195E-11 |
| 10 | -0.00017812 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.7 | mm | 0.211 | printed | table 5 in text.md |
| f_2 | focal length | position 2 | 71.5 | mm | 0.286 | printed | table 5 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 500.3, 500.6 and 499.9 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
