# Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5

- lens: US6072637A/embodiment-3
- source: US6072637A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 178
- f_number: 4.12 to 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39.1 to 178 mm at f/4.12 to 9.5. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d16 | d20 |
|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.12 | 4.442 | 7.4 | 23.776 | 6.811634 |
| 2 | 87.3 | 7 | 19.863 | 5.6 | 10.154 | 38.87266 |
| 3 | 178 | 9.5 | 31.218 | 1.9 | 2.5 | 88.36875 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.212 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 25.25 | 0.7 | air | asphere |
| 3 | 27.548 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 1260.906 | d4 | air |  |
| 5 | -52.046 | 1.4 | 1.805 / 40.97 | element 3, asphere |
| 6 | 13.245 | 0.6 | air |  |
| 7 | 13.812 | 4.5 | 1.78472 / 25.75 | element 4 |
| 8 | 120.877 | d8 | air | asphere |
| 9 | infinity | 11 | 1.5168 / 64.2 | plate |
| 10 | infinity | 0.2 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 24.346 | 1.735 | 1.84666 / 23.82 | element 5 |
| 13 | 14.575 | 0.3 | air |  |
| 14 | 14.881 | 4.7 | 1.51728 / 69.43 | element 6 |
| 15 | -20.102 | 0.2 | air | asphere |
| 16 | infinity | d16 | air |  |
| 17 | -44.759 | 4 | 1.84666 / 23.82 | element 7, asphere |
| 18 | -23.675 | 3.6 | air | asphere |
| 19 | -14.62 | 1.302 | 1.67003 / 47.15 | element 8 |
| 20 | 125.845 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -7.2513E-07 | 2.7339E-09 | -4.3931E-11 | 2.0537E-13 | -4.0923E-16 |
| 5 | 0 | 1.5645E-05 | 9.0716E-08 | -1.2069E-10 | -1.8612E-12 | -2.7882E-15 |
| 8 | 0 | 3.2037E-05 | 1.2256E-07 | 2.8467E-09 | -1.2153E-11 | -1.1544E-13 |
| 15 | 0 | 5.6687E-06 | 6.7729E-07 | -1.7843E-08 | 2.0784E-10 | -2.2445E-13 |
| 17 | 0 | -2.1161E-06 | -9.6065E-08 | 5.3593E-09 | -2.346E-11 | -1.0282E-14 |
| 18 | 0 | -1.5685E-05 | -1.3645E-07 | 2.2253E-09 | 1.5154E-11 | -1.3329E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 87.3 | mm | 0.349 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 178 | mm | 0.712 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has a plane plate, 11 mm thick, in front of the stop.
- A8 of surface 2 is printed as -0.43931 x 10^-.10 and read as x 10^-10.
- The table was read by an AI from the text of the patent and traced before it was taken.
