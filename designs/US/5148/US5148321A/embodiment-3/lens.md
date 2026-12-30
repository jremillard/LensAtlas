# Zoom lens, 9 elements, 35 to 70 mm, f/4.06 to 7.2

- lens: US5148321A/embodiment-3
- source: US5148321A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.06 to 7.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 9
elements and 1 aspheric surface. The focal length is 35 to 70 mm at f/4.06 to 7.2. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 35 | 4.06 | 2.413 | 8.872 | 6.381868 |
| 2 | 50 | not given | 6.323 | 4.961 | 17.63659 |
| 3 | 70 | 7.2 | 9.146 | 2.139 | 32.48002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1053 | 0.95 | 1.76182 / 26.55 | element 1 |
| 2 | 8.6794 | 3.1673 | 1.62374 / 47.1 | element 2 |
| 3 | 15.4079 | d3 | air |  |
| 4 | infinity | 1.2803 | air | stop |
| 5 | -12.1406 | 0.7107 | 1.58904 / 53.2 | element 3 |
| 6 | -50.4567 | 0.1 | air |  |
| 7 | 12.7936 | 2.3159 | 1.6727 / 32.1 | element 4 |
| 8 | 12.1983 | 0.4071 | air |  |
| 9 | 27.9667 | 2.0993 | 1.51633 / 64.15 | element 5 |
| 10 | -19.5626 | 1.8038 | air |  |
| 11 | 33.3262 | 2.3263 | 1.56384 / 60.69 | element 6 |
| 12 | -35.3802 | d12 | air | asphere |
| 13 | -13.5443 | 1.5848 | 1.84666 / 23.78 | element 7 |
| 14 | -12.5442 | 0.1163 | air |  |
| 15 | -21.0657 | 1.38 | 1.7725 / 49.66 | element 8 |
| 16 | -111.9229 | 2.9383 | air |  |
| 17 | -18.0059 | 1.58 | 1.713 / 53.84 | element 9 |
| 18 | -45.6037 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 7.7404E-05 | -1.4976E-06 | 4.6999E-08 | -5.8373E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B, C and D are the aspheric terms of 4th, 6th, 8th and 10th order.
- r_18 is printed as -145.6037. With -45.6037 all three printed focal lengths 35, 50 and 70 come out
  within 0.01 % (37.6, 61.7 and 107.5 with the printed value). -45.6037 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
