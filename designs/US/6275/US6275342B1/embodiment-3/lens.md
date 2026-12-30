# Scanner zoom lens with 2 diffractive faces, 52.7 to 88.9 mm

- lens: US6275342B1/embodiment-3
- source: US6275342B1
- example: Embodiment 3, table 3 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.7 to 88.9
- f_number: 5.73 to 4.98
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
| 1 | 52.7 | 305.78 | 5.73 | 52.34 | 84.494 |
| 2 | 70.8 | 318.63 | 5.4 | 20.42 | 103.716 |
| 3 | 88.9 | 313.62 | 4.98 | 1.5 | 127.893 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 333.14 | 3.29 | 1.6465 / 55.5 | element 1, asphere |
| 2 | 36.39 | 22.8 | air |  |
| 3 | 58.22 | 7 | 1.7521 / 30.6 | diffractive, element 2 |
| 4 | 88.44 | d4 | air | asphere |
| 5 | 22.54 | 7 | 1.5773 / 62.7 | element 3, asphere |
| 6 | -336.12 | 3.72 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 56.4 | 2.5 | 1.755 / 27.6 | element 4 |
| 9 | 23.29 | 4.26 | air | asphere |
| 10 | -29 | 7 | 1.5348 / 52.8 | diffractive, element 5, asphere |
| 11 | -25.78 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.4038E-06 | 1.3574E-10 | -1.7083E-12 | 1.6432E-15 |
| 4 | 0 | 1.9552E-07 | -4.9994E-10 | -2.1932E-12 | 4.4611E-15 |
| 5 | 0 | -3.1697E-06 | -9.8149E-09 | 3.2626E-12 | -1.1105E-13 |
| 9 | 0 | 1.1398E-05 | 3.2299E-08 | 1.2384E-10 | 1.9548E-14 |
| 10 | 0 | -3.7706E-06 | 2.355E-08 | 0 | 0 |
| 11 | 0 | 2.4961E-07 | 8.2211E-09 | -2.9921E-11 | -1.4574E-13 |

| surface | C2 |
|---|---|
| 3 | 2.242E-05 |
| 10 | -0.00013525 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.7 | mm | 0.211 | printed | table 3 in text.md |
| f_2 | focal length | position 2 | 70.8 | mm | 0.283 | printed | table 3 in text.md |
| f_3 | focal length | position 3 | 88.9 | mm | 0.356 | printed | table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The radius of surface 11 is printed 25.78, without a minus sign. With -25.78 all three printed
  focal lengths fit exactly.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.03.
  The distance from the original to the image is then 500.3, 500.4 and 500.7 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
