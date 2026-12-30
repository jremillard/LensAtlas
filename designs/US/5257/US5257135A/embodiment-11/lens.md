# Zoom lens, 9 elements, 28.8 to 82.5 mm, f/4.1 to 5.8

- lens: US5257135A/embodiment-11
- source: US5257135A
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system". It has 9
elements and 10 aspheric surfaces. The focal length is 28.8 to 82.5 mm at f/4.1 to 5.8. The table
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
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d11 | d12 | d18 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 4.1 | 0.89 | 6.89 | 7 | 40.82084 |
| 2 | 50 | 4.9 | 18.665 | 4.092 | 4 | 50.00712 |
| 3 | 82.5 | 5.8 | 34.819 | 3 | 1 | 57.31022 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.043 | 1.7 | 1.84666 / 23.82 | element 1 |
| 2 | 51 | 8.7 | 1.67 / 57.07 | element 2 |
| 3 | 832.827 | 0.1 | air |  |
| 4 | 35.347 | 4 | 1.7725 / 49.77 | element 3 |
| 5 | 37.098 | d5 | air |  |
| 6 | 27.459 | 2.5 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 10.177 | 7 | air |  |
| 8 | -122.699 | 2 | 1.7725 / 49.77 | element 5, asphere |
| 9 | 25.879 | 1.607 | air | asphere |
| 10 | 86.483 | 2 | 1.80518 / 25.43 | element 6, asphere |
| 11 | -66.698 | d11 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 13.99 | 3.5 | 1.5168 / 64.2 | element 7, asphere |
| 14 | -260.05 | 1 | air | asphere |
| 15 | 118.546 | 3.5 | 1.5168 / 64.2 | element 8, asphere |
| 16 | -22.353 | 1 | air | asphere |
| 17 | 42.106 | 2.868 | 1.84666 / 23.83 | element 9, asphere |
| 18 | 16.572 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -2.3597E-05 | 0 | 0 |
| 8 | 0 | -8.8303E-06 | -4.6071E-07 | -9.264E-10 |
| 9 | 0 | 2.2869E-06 | 1.8932E-09 | -1.5505E-11 |
| 10 | 0 | 3.1762E-05 | 9.4956E-08 | 7.3385E-10 |
| 11 | 0 | -2.9549E-05 | -2.0095E-07 | -1.8182E-09 |
| 13 | 0 | -2.1763E-05 | -1.5108E-07 | -1.2117E-09 |
| 14 | 0 | 3.6167E-05 | 7.6303E-08 | -1.4218E-09 |
| 15 | 0 | -1.4608E-06 | 4.097E-08 | 2.1406E-10 |
| 16 | 0 | 5.9524E-06 | -3.282E-08 | -3.9589E-10 |
| 17 | 0 | -5.0851E-05 | -1.6328E-07 | -4.5463E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.021 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
