# Scanner zoom lens with 2 diffractive faces, 53 to 90 mm

- lens: US6172818B1/example-1
- source: US6172818B1
- example: Example 1, table 1 in text.md
- type: document scanner lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 53 to 90
- f_number: 5.75 to 5.02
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
| 1 | 53 | 304.83 | 5.75 | 60.61 | 2.58 | 84.964 |
| 2 | 71.6 | 323.87 | 5.43 | 22.62 | 4.7 | 101.907 |
| 3 | 90 | 321.48 | 5.02 | 0.35 | 6.48 | 124.154 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.33 | 2.5 | 1.487 / 70.4 | element 1 |
| 2 | 29.86 | 18.82 | air | asphere |
| 3 | 81.83 | 6.57 | 1.6755 / 51.5 | diffractive, element 2, asphere |
| 4 | 200.01 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 21.67 | 7 | 1.6147 / 49.5 | diffractive, element 3, asphere |
| 7 | -381.27 | 1.74 | air |  |
| 8 | 95.66 | 3.19 | 1.755 / 27.6 | element 4 |
| 9 | 23.98 | d9 | air | asphere |
| 10 | -26.77 | 7 | 1.487 / 70.4 | element 5, asphere |
| 11 | -22.43 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3359E-06 | -1.2766E-10 | -1.9296E-12 | -2.5547E-15 |
| 3 | 0 | 1.0356E-06 | 8.6442E-10 | 0 | 0 |
| 6 | 0 | -5.9696E-07 | -4.9461E-09 | -2.8552E-11 | 0 |
| 9 | 0 | 1.7603E-05 | 4.4794E-08 | -1.1964E-10 | 5.5552E-13 |
| 10 | 0 | -4.9193E-06 | -4.3328E-08 | -1.9739E-10 | -4.2486E-13 |
| 11 | 0 | 1.7906E-07 | -1.5165E-08 | -1.1528E-10 | 3.8339E-13 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | 6.601E-05 | -9.028E-08 | 9.9452E-11 | 0 |
| 6 | -0.00012688 | 1.8458E-07 | -5.8796E-10 | -3.5241E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53 | mm | 0.212 | printed | table 1 in text.md |
| f_2 | focal length | position 2 | 71.6 | mm | 0.286 | printed | table 1 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (B1 H^2 + B2 H^4 + ...) at 587.56 nm. Here
  C2, C4 and so on are these B1, B2 and so on.
- The object distances are calculated from the printed magnifications -1/6.05, -1/4.28 and -1/3.02.
  The distance from the original to the image is then 499.8, 499.9 and 499.3 mm, practically
  constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
