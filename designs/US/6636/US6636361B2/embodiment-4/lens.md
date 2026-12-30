# Zoom projection lens, 12 elements, 34.8 to 44.9 mm, f/2.05 to 2.36

- lens: US6636361B2/embodiment-4
- source: US6636361B2
- example: Numerical embodiment 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 34.8 to 44.9
- f_number: 2.05 to 2.36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image display
apparatus using the same". It has 12 elements and 1 aspheric surface. The focal length is 34.8 to
44.9 mm at f/2.05 to 2.36. The table gives 2 positions.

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

| position | focal length | F-number | d6 | d11 | d15 | d20 | d22 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 34.8 | 2.05 | 14.21 | 8.75 | 8.2 | 0.5 | 10.5 | 0.7973577 |
| 2 | 44.9 | 2.36 | 1.04 | 9.51 | 10.41 | 10.7 | 10.5 | 0.8008113 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.123 | 1.6 | 1.582 / 50 | element 1 |
| 2 | 23.735 | 6.86 | air |  |
| 3 | -78.978 | 1.5 | 1.487 / 70.2 | element 2 |
| 4 | 54.486 | 0.27 | air |  |
| 5 | 39.218 | 4.03 | 1.806 / 40.9 | element 3 |
| 6 | 570.446 | d6 | air |  |
| 7 | 69.8324 | 3.21 | 1.785 / 45.1 | element 4, asphere |
| 8 | -202.415 | 0.15 | air |  |
| 9 | 53.569 | 5.08 | 1.827 / 38.2 | element 5 |
| 10 | -42.304 | 1.35 | 1.847 / 23.9 | element 6 |
| 11 | 908.451 | d11 | air |  |
| 12 | 320.798 | 2.24 | 1.834 / 37.2 | element 7 |
| 13 | -62.162 | 0.15 | air |  |
| 14 | 353.026 | 0.95 | 1.587 / 39.4 | element 8 |
| 15 | 21.684 | d15 | air |  |
| 16 | -16.6 | 1.54 | 1.728 / 28.5 | element 9 |
| 17 | 62.664 | 9.28 | 1.487 / 70.2 | element 10 |
| 18 | -24.65 | 0.15 | air |  |
| 19 | -243.406 | 4.56 | 1.658 / 50.9 | element 11 |
| 20 | -38.017 | d20 | air |  |
| 21 | 83.906 | 5.69 | 1.744 / 44.8 | element 12 |
| 22 | -85.397 | d22 | air |  |
| 23 | infinity | 27 | 1.516 / 64.1 | prism, filter or cover |
| 24 | infinity | 0 | air |  |
| 25 | infinity | 0.2 | 1.5 / 65 | prism, filter or cover |
| 26 | infinity | 0 | air |  |
| 27 | infinity | 1.1 | 1.52 / 65 | prism, filter or cover |
| 28 | infinity | 0 | air |  |
| 29 | infinity | 1.2 | 1.46 / 65 | prism, filter or cover |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -3.263 | -9.545E-07 | 5.148E-11 | -1.92E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 34.8 | mm | 0.139 | printed | Numerical embodiment 4 in text.md |
| f_2 | focal length | position 2 | 44.9 | mm | 0.18 | printed | Numerical embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radii of the aspheric surfaces are printed as curvature 1/r and are turned into radii here:
  surface 7.
- The text says that the stop stands between the second and the third lens group. Its place is only
  in the drawing.
- The table was read by an AI from the text of the patent and traced before it was taken.
