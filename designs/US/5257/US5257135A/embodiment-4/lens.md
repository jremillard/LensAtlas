# Zoom lens, 6 elements, 36 to 102 mm, f/4.6 to 5.65

- lens: US5257135A/embodiment-4
- source: US5257135A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 4.6 to 5.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 6
elements and 7 aspheric surfaces. The focal length is 36 to 102 mm at f/4.6 to 5.65. The table gives
3 positions.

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
| 1 | 36 | 4.6 | 1.8 | 24.914 | 51.28129 |
| 2 | 60.6 | 5.2 | 13.24 | 12.024 | 64.16958 |
| 3 | 102 | 5.65 | 27.783 | 1.5 | 74.6917 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -117.881 | 2.5 | 1.762 / 40.36 | element 1 |
| 2 | 40.885 | 2.1 | air | asphere |
| 3 | 34.061 | 6.3 | 1.6583 / 58.52 | element 2 |
| 4 | -43.513 | d4 | air |  |
| 5 | -39.46 | 1.5 | 1.7545 / 51.57 | element 3, asphere |
| 6 | 18.195 | 4.7 | air |  |
| 7 | 50.487 | 4 | 1.7552 / 27.51 | element 4, asphere |
| 8 | -155.711 | d8 | air | asphere |
| 9 | infinity | 2.5 | air | stop |
| 10 | 15.844 | 6.5 | 1.618 / 63.39 | element 5, asphere |
| 11 | -89.936 | 5.45 | air |  |
| 12 | -38.14 | 4.7 | 1.84666 / 23.82 | element 6, asphere |
| 13 | 156.985 | d13 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.0811E-06 | 5.3548E-09 | 4.6696E-12 | 0 | 0 |
| 5 | 0 | 5.5742E-05 | -3.9986E-07 | 2.4204E-09 | -1.01E-11 | 2.52E-14 |
| 7 | 0 | -8.1496E-05 | 1.2724E-07 | -1.651E-09 | -2.34E-11 | 4.95E-14 |
| 8 | 0 | -6.3147E-05 | 3.8948E-08 | -2.4566E-09 | -1.6357E-12 | 7.1514E-15 |
| 10 | 0 | -1.373E-05 | 4.3733E-08 | -1.6005E-09 | 1.0247E-11 | -2.8777E-14 |
| 12 | 0 | 6.3464E-05 | -6.2425E-08 | -9.4682E-10 | 0 | 0 |
| 13 | 0 | 1.194E-04 | 3.1156E-07 | 2.8779E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
