# Zoom lens, 7 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-6
- source: US5257135A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 7
elements and 9 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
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
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.89 | 7.72 | 6 | 40.7668 |
| 2 | 50 | 4.9 | 18.275 | 4.513 | 3.5 | 49.97471 |
| 3 | 82.5 | 5.8 | 34.261 | 3.001 | 1 | 57.48818 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.658 | 1.7 | 1.84666 / 23.83 | element 1 |
| 2 | 37.78 | 2 | air |  |
| 3 | 38.283 | 15 | 1.671 / 51.73 | element 2 |
| 4 | 242.104 | d4 | air | asphere |
| 5 | 23.724 | 2.5 | 1.7725 / 49.77 | element 3, asphere |
| 6 | 10.575 | 7 | air |  |
| 7 | 211.394 | 2 | 1.7725 / 49.77 | element 4, asphere |
| 8 | 16.698 | 1.52 | air | asphere |
| 9 | 25.139 | 2 | 1.80518 / 25.43 | element 5, asphere |
| 10 | 81.018 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 13.819 | 8 | 1.4931 / 83.58 | element 6, asphere |
| 13 | -19.659 | 1 | air | asphere |
| 14 | 39.526 | 2.868 | 1.84666 / 23.83 | element 7, asphere |
| 15 | 20.319 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 1.8278E-08 | 0 | 0 | 0 | 0 |
| 5 | 0 | -2.2818E-05 | 0 | 0 | 0 | 0 |
| 7 | 0 | -6.8635E-06 | -4.6873E-07 | -9.9452E-10 | 1.223E-11 | 1.4053E-13 |
| 8 | 0 | 1.1462E-06 | 1.0111E-08 | 3.9871E-11 | 1.1321E-13 | 2.8142E-16 |
| 9 | 0 | 3.305E-05 | 9.6637E-08 | 7.1135E-10 | 7.8628E-13 | -4.1659E-14 |
| 10 | 0 | -2.7761E-05 | -2.091E-07 | -1.8536E-09 | -4.4169E-12 | 3.56E-14 |
| 12 | 0 | -3.1429E-05 | -1.8195E-07 | -8.647E-10 | -9.5502E-12 | -6.9719E-14 |
| 13 | 0 | 3.2433E-05 | 5.3725E-08 | -1.823E-09 | -3.4886E-11 | -2.9725E-13 |
| 14 | 0 | -4.6766E-05 | -1.8834E-07 | -4.8992E-09 | -1.3229E-11 | 7.833E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.032 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
