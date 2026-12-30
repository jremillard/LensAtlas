# Scanner zoom lens with 2 diffractive faces, 52.2 to 88.8 mm

- lens: US6172818B1/example-2
- source: US6172818B1
- example: Example 2, table 2 in text.md
- type: document scanner lens
- elements: 6
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 52.2 to 88.8
- f_number: 5.81 to 5.16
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: at the paraxial image of the object; the patent does not print its distance. It is
  the last thickness.

| position | focal length | object distance | F-number | d4 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 52.2 | 300.15 | 5.81 | 61.61 | 4.69 | 89.762 |
| 2 | 70.5 | 312.84 | 5.53 | 27.84 | 8.43 | 107.234 |
| 3 | 88.8 | 306.47 | 5.16 | 7.39 | 11.07 | 130.803 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.3 | 2.5 | 1.62 / 60.3 | diffractive, element 1 |
| 2 | 30.95 | 18.28 | air | asphere |
| 3 | 54.1 | 3.15 | 1.6497 / 33.6 | element 2, asphere |
| 4 | 100.02 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 21.93 | 6.2 | 1.5907 / 58.9 | element 3, asphere |
| 7 | -313.39 | 2.2 | air |  |
| 8 | 87.5 | 3.12 | 1.7491 / 34.6 | element 4 |
| 9 | 24.92 | d9 | air | asphere |
| 10 | -25.96 | 3.42 | 1.7479 / 31.9 | element 5, asphere |
| 11 | -36.31 | 1.02 | air | asphere |
| 12 | -50.13 | 3.81 | 1.5704 / 63.2 | element 6 |
| 13 | -26.01 | d13 | air | diffractive, to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.5738E-06 | -4.0918E-10 | -5.7691E-12 | 2.7173E-15 |
| 3 | 0 | 5.4933E-09 | 7.2382E-10 | -3.4693E-12 | 4.5034E-15 |
| 6 | 0 | -7.5015E-07 | -3.1758E-09 | -2.1935E-11 | -3.1253E-14 |
| 9 | 0 | 1.525E-05 | 4.578E-08 | -5.0688E-11 | 2.057E-13 |
| 10 | 0 | -1.9975E-07 | 3.271E-08 | -3.4527E-10 | 3.4692E-13 |
| 11 | 0 | 1.5186E-06 | 2.6729E-08 | -1.9751E-10 | 3.9507E-13 |
| 13 | 0 | 7.6389E-07 | -3.7449E-09 | 0 | 0 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -5.1493E-06 | 4.2511E-08 | -2.8183E-11 |
| 13 | -0.00013992 | 1.6053E-07 | -1.106E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.2 | mm | 0.209 | printed | table 2 in text.md |
| f_2 | focal length | position 2 | 70.5 | mm | 0.282 | printed | table 2 in text.md |
| f_3 | focal length | position 3 | 88.8 | mm | 0.355 | printed | table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 499.9, 500.0 and 499.4 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
