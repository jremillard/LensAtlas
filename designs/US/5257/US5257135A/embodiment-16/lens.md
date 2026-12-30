# Zoom lens, 6 elements, 28.8 to 82.5 mm, f/4.6 to 5.65

- lens: US5257135A/embodiment-16
- source: US5257135A
- example: Embodiment 16 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.6 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.6 to 5.65. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent writes the conic as 1 - ε c² r²; here K = ε - 1.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 |
|---|---|---|---|---|---|
| 1 | 28.8 | 4.6 | 1 | 26.237 | 37.68014 |
| 2 | 48 | 5.2 | 5.858 | 11.564 | 49.35163 |
| 3 | 82.5 | 5.65 | 21.834 | 1.5 | 54.80552 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 1.547 | 1.77551 / 37.9 | element 1 |
| 2 | 36.223 | 0.987 | air | asphere |
| 3 | 26.954 | 7 | 1.6968 / 56.47 | element 2, asphere |
| 4 | -115.007 | d4 | air | asphere |
| 5 | 2459.963 | 1.567 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 12.547 | 4.91 | air |  |
| 7 | 42.165 | 2.675 | 1.70055 / 27.58 | element 4, asphere |
| 8 | -1399.991 | d8 | air | asphere |
| 9 | infinity | 1.901 | air | stop |
| 10 | 15.852 | 4.987 | 1.618 / 63.39 | element 5, asphere |
| 11 | -59.042 | 5.372 | air |  |
| 12 | -46.398 | 5.824 | 1.84666 / 23.83 | element 6, asphere |
| 13 | 125.497 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.7271E-06 | -1.204E-08 | 3.0524E-11 | 0 | 0 |
| 3 | 0 | -1.207E-06 | -2.638E-08 | 6.9558E-11 | 0 | 0 |
| 4 | 0 | -3.6144E-06 | 1.6815E-09 | 2.8233E-11 | 0 | 0 |
| 5 | 0 | 1.0896E-05 | -2.7661E-07 | 1.6531E-09 | -6.8196E-12 | 1.5593E-14 |
| 7 | 0 | -4.3856E-05 | 3.2427E-07 | 1.9815E-09 | -1.58E-11 | 3.0629E-14 |
| 8 | 0 | -7.3641E-05 | 2.2588E-07 | -1.0888E-09 | -1.2742E-12 | -2.7488E-14 |
| 10 | 0 | -1.7075E-05 | 4.7819E-08 | -2.4037E-09 | 1.9222E-11 | -5.4054E-14 |
| 12 | 0 | 3.2772E-05 | 2.3001E-08 | -1.0506E-09 | 0 | 0 |
| 13 | 0 | 9.8033E-05 | 2.2288E-07 | 2.6523E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 48 | mm | 0.192 | printed | Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A12 of surface 5 is printed as 0.15593 x 10^-- , without its power. 10^-13 is used: the other
  terms of this surface are about four times those of embodiment 21, which has 0.35 x 10^-14. It has
  no effect near the axis, so it could not be tested.
- A8 of surface 8 is printed as -10888 x 10^-8, without its decimal point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0089 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
