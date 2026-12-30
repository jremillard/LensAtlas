# Zoom lens, 9 elements, 39.1 to 126.1 mm, f/4.8 to 10.6

- lens: US5745299A/embodiment-1
- source: US5745299A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 126.1
- f_number: 4.8 to 10.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 3
aspheric surfaces. The focal length is 39.1 to 126.1 mm at f/4.8 to 10.6. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d6 | d11 | d16 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.8 | 2.0558 | 3.1433 | 13.7935 | 8.794028 |
| 2 | 70.2 | not given | 13.3436 | 3.3433 | 6.0523 | 31.57532 |
| 3 | 126.1 | 10.6 | 22.0182 | 4.1433 | 1.1607 | 70.21103 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.025 | 3.7 | 1.84666 / 23.83 | element 1 |
| 2 | 15.153 | 0.328 | air |  |
| 3 | 12.942 | 0.44 | 1.52725 / 42.32 | element 2, asphere |
| 4 | 14.406 | 2.736 | 1.54814 / 45.82 | element 3 |
| 5 | 24.7 | d5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -9.09 | 1.4 | 1.7995 / 42.34 | element 4 |
| 8 | -13.217 | 0.1 | air |  |
| 9 | 49.334 | 4.608 | 1.48749 / 70.44 | element 5 |
| 10 | -9.538 | 0.2 | 1.52725 / 42.32 | element 6 |
| 11 | -11.054 | d11 | air | asphere |
| 12 | -73.113 | 3.692 | 1.68893 / 31.16 | element 7 |
| 13 | -22.331 | 0.2 | 1.52725 / 42.32 | element 8 |
| 14 | -38.186 | 2.689 | air | asphere |
| 15 | -13.701 | 1.6 | 1.6968 / 55.46 | element 9 |
| 16 | 532.222 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.14332 | 4.02717E-07 | -1.48846E-07 | 2.6298E-09 | -1.92158E-11 |
| 11 | -0.41752 | 4.64294E-05 | 5.27129E-07 | -2.09743E-08 | 2.97115E-10 |
| 14 | 8.76917 | -5.67625E-05 | 2.42259E-07 | -2.64852E-09 | 1.00096E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 126.1 | mm | 0.504 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text has lost the minus signs of the powers of ten of the aspheric terms ("4.02717E 7"). Taken
  as negative powers.
- The table was read by an AI from the text of the patent and traced before it was taken.
