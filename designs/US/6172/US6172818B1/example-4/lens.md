# Scanner zoom lens with 2 diffractive faces, 52.6 to 89.8 mm

- lens: US6172818B1/example-4
- source: US6172818B1
- example: Example 4, table 4 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.6 to 89.8
- f_number: 5.74 to 5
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 52.6 | 301.75 | 5.74 | 59.48 | 2.02 | 88.152 |
| 2 | 71.3 | 319.67 | 5.41 | 22.06 | 4.6 | 105.198 |
| 3 | 89.8 | 316.4 | 5 | 0.1 | 6.6 | 127.82 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 892.1 | 2.5 | 1.487 / 70.4 | element 1, asphere |
| 2 | 33.83 | 23.5 | air | diffractive, asphere |
| 3 | 58.65 | 2.5 | 1.7457 / 40.8 | element 2 |
| 4 | 84.91 | d4 | air |  |
| 5 | 23.39 | 7 | 1.5345 / 64.7 | element 3, asphere |
| 6 | -208.23 | 3.06 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 55.03 | 3.04 | 1.7537 / 28.9 | element 4 |
| 9 | 24.79 | d9 | air | asphere |
| 10 | -22.06 | 6.8 | 1.487 / 70.4 | diffractive, element 5, asphere |
| 11 | -20.61 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.7638E-06 | -3.2689E-09 | 3.1282E-12 | -1.2245E-15 |
| 2 | 0 | -1.5723E-07 | -3.593E-09 | 0 | 0 |
| 5 | 0 | -2.6879E-06 | -1.0281E-08 | 7.428E-12 | -8.3045E-14 |
| 9 | 0 | 1.0546E-05 | 7.6799E-09 | 9.2557E-11 | -5.9229E-13 |
| 10 | 0 | -6.5378E-07 | -2.9145E-08 | 0 | 0 |
| 11 | 0 | 3.9938E-06 | 1.9933E-10 | -6.7106E-11 | 5.5502E-13 |

| surface | C2 |
|---|---|
| 2 | 4.1737E-05 |
| 10 | -0.00013666 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.6 | mm | 0.21 | printed | table 4 in text.md |
| f_2 | focal length | position 2 | 71.3 | mm | 0.285 | printed | table 4 in text.md |
| f_3 | focal length | position 3 | 89.8 | mm | 0.359 | printed | table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 499.9, 500.0 and 499.4 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
