# Zoom lens, 15 elements, 22.5 to 215 mm, f/4.1 to 5.8

- lens: US5973854A/embodiment-2
- source: US5973854A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.5 to 215
- f_number: 4.1 to 5.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 15 elements and 3
aspheric surfaces. The focal length is 22.5 to 215 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d13 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 22.5 | 4.1 | 0.899 | 21.762 | 4.85 | 5 | 29.43856 |
| 2 | 68.2 | 5.5 | 21.119 | 9.674 | 1.35 | 16.149 | 50.44252 |
| 3 | 215 | 5.8 | 49.282 | 0.7 | 0.45 | 19.987 | 60.46103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.532 | 1.8 | 1.834 / 37.05 | element 1 |
| 2 | 53.939 | 6.3 | 1.4931 / 83.58 | element 2 |
| 3 | -459.002 | 0.1 | air |  |
| 4 | 49.474 | 5.34 | 1.4931 / 83.58 | element 3 |
| 5 | 389.658 | d5 | air |  |
| 6 | 81.484 | 1 | 1.6172 / 54 | element 4, asphere |
| 7 | 15.452 | 6.63 | air |  |
| 8 | -36.078 | 1 | 1.7545 / 51.57 | element 5 |
| 9 | 54.875 | 0.1 | air |  |
| 10 | 28.648 | 3.51 | 1.75 / 25.14 | element 6 |
| 11 | -36.737 | 1.12 | air |  |
| 12 | -21.151 | 1 | 1.7545 / 51.57 | element 7 |
| 13 | 184.647 | d13 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 21.71 | 3.18 | 1.48749 / 70.44 | element 8 |
| 16 | -49.288 | 0.1 | air |  |
| 17 | 20.752 | 3.24 | 1.48749 / 70.44 | element 9 |
| 18 | -103.029 | 1.64 | air |  |
| 19 | -30.657 | 1 | 1.80741 / 31.59 | element 10 |
| 20 | 52.901 | d20 | air |  |
| 21 | 22.63 | 3.66 | 1.50378 / 66.89 | element 11 |
| 22 | -32.955 | 0.1 | air |  |
| 23 | -59.941 | 2.41 | 1.7985 / 22.6 | element 12 |
| 24 | -29.499 | 0.27 | air |  |
| 25 | -82.492 | 1 | 1.77551 / 37.9 | element 13, asphere |
| 26 | 27.975 | 0.1 | air | asphere |
| 27 | 13.222 | 1 | 1.48749 / 70.44 | element 14 |
| 28 | 12.872 | d28 | air |  |
| 29 | 25.688 | 1.51 | 1.7545 / 51.57 | element 15 |
| 30 | 30.013 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 7.3951E-06 | -3.8618E-08 | 8.0394E-10 | -9.1685E-12 | 6.7985E-14 | -2.5355E-16 | 3.7459E-19 |
| 25 | 0 | -7.0682E-06 | -1.4312E-08 | -8.4007E-09 | -1.0069E-11 | 8.4118E-13 | 2.1686E-14 | -2.7577E-16 |
| 26 | 0 | 6.581E-05 | 2.9695E-07 | -1.1289E-08 | -3.2099E-11 | 2.2579E-12 | 1.7298E-14 | -3.6261E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.5 | mm | 0.09 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68.2 | mm | 0.273 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 215 | mm | 0.86 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A6 of surface 26 is printed as 0.29695 x 10^-5 and was read as x 10^-6, as in embodiment 7
  (0.30519 x 10^-6): only then do the rays of the full aperture meet.
- A14 of surface 26 is printed as 0.17298 x 10^-1 and was read as x 10^-13, as in embodiment 7
  (0.16310 x 10^-13).
- A16 of surface 6 is printed as 0.37459 x 10^-10-18 and was read as x 10^-18, as in embodiment 7.
- The table was read by an AI from the text of the patent and traced before it was taken.
