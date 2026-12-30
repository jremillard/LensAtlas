# Zoom projection lens, 12 elements, 33.5 to 39.9 mm, f/1.99 to 2.19

- lens: US6636361B2/embodiment-5
- source: US6636361B2
- example: Numerical embodiment 5 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 33.5 to 39.9
- f_number: 1.99 to 2.19
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display
apparatus using the same". It has 12 elements and 2 aspheric surfaces. The focal length is 33.5 to
39.9 mm at f/1.99 to 2.19. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d11 | d14 | d19 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 33.5 | 1.99 | 14.12 | 5.19 | 9.13 | 0.51 | 10.5 | 2.353835 |
| 2 | 39.9 | 2.19 | 2.58 | 5.2 | 12.03 | 9.14 | 10.5 | 2.348076 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150 | 1.6 | 1.583 / 59.4 | element 1 |
| 2 | 26.5322 | 6.35 | air | asphere |
| 3 | -146.792 | 1.5 | 1.505 / 67.8 | element 2 |
| 4 | 39.089 | 0.71 | air |  |
| 5 | 36.117 | 6.6 | 1.742 / 46.4 | element 3 |
| 6 | -308.034 | d6 | air |  |
| 7 | 54.151 | 3.34 | 1.792 / 44.7 | element 4 |
| 8 | -1194.333 | 0.29 | air |  |
| 9 | 45.392 | 5.32 | 1.797 / 41.1 | element 5 |
| 10 | -37.206 | 1.35 | 1.847 / 23.9 | element 6 |
| 11 | 395.048 | d11 | air |  |
| 12 | -342.912 | 2.4 | 1.847 / 23.9 | element 7 |
| 13 | -38.953 | 0.95 | 1.564 / 46.7 | element 8 |
| 14 | 25.682 | d14 | air |  |
| 15 | -18.197 | 1.45 | 1.728 / 28.5 | element 9 |
| 16 | 53.613 | 7.16 | 1.497 / 81.5 | element 10 |
| 17 | -27.615 | 0.15 | air |  |
| 18 | -731.896 | 5.03 | 1.607 / 56.7 | element 11 |
| 19 | -34.72 | d19 | air |  |
| 20 | 76.3942 | 5.99 | 1.743 / 49.3 | element 12, asphere |
| 21 | -71.438 | d21 | air |  |
| 22 | infinity | 27 | 1.516 / 64.1 | prism, filter or cover |
| 23 | infinity | 0 | air |  |
| 24 | infinity | 0.2 | 1.5 / 65 | prism, filter or cover |
| 25 | infinity | 0 | air |  |
| 26 | infinity | 1.1 | 1.52 / 65 | prism, filter or cover |
| 27 | infinity | 0 | air |  |
| 28 | infinity | 1.2 | 1.46 / 65 | prism, filter or cover |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.05131 | -7.419E-07 | 1.503E-09 | -1.677E-11 | 3.728E-14 |
| 20 | -2.598 | -6.262E-07 | -8.072E-10 | 5.038E-12 | -6.997E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 33.5 | mm | 0.134 | printed | Numerical embodiment 5 in text.md |
| f_2 | focal length | position 2 | 39.9 | mm | 0.16 | printed | Numerical embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of the aspheric surfaces are printed as curvature 1/r and are turned into radii here:
  surface 2, surface 20.
- The text says that the stop stands between the second and the third lens group. Its place is only
  in the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
