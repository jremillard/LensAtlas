# Zoom lens, 7 elements, 36.1 to 101.8 mm, f/3.7 to 8.7

- lens: US5539582A/embodiment-1
- source: US5539582A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 101.8
- f_number: 3.7 to 8.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 36.1 to 101.8 mm at f/3.7 to 8.7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 36.1 | 3.7 | not given | 19.931 | 15.818 | 11.088964 |
| 2 | 60.6 | 5.8 | not given | 13.439 | 5.604 | 38.025751 |
| 3 | 101.8 | 8.7 | not given | 3.2 | 3 | 66.677179 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2428.363 | 1.5 | 1.713 / 53.93 | element 1 |
| 2 | 16.251 | 1.6 | air |  |
| 3 | 17.906 | 4.2 | 1.6398 / 34.55 | element 2 |
| 4 | 63.604 | d4 | air |  |
| 5 | 14.696 | 5.2 | 1.62041 / 60.29 | element 3, asphere |
| 6 | -124.138 | 0.25 | air |  |
| 7 | -649.697 | 5.05 | 1.84666 / 23.82 | element 4 |
| 8 | 13.93 | 0.55 | air |  |
| 9 | 21.323 | 3.77 | 1.68893 / 31.16 | element 5 |
| 10 | -42.124 | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -58.12 | 3.4 | 1.5834 / 30.23 | element 6, asphere |
| 13 | -19.853 | 3.1 | air |  |
| 14 | -15.334 | 1.5 | 1.6968 / 56.47 | element 7 |
| 15 | -724.029 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.1494E-05 | -7.9914E-08 | -4.2363E-10 | -5.3532E-13 | 2.2474E-14 |
| 12 | 0 | 1.0053E-05 | -1.9089E-08 | 4.0223E-10 | 5.2816E-12 | -3.8351E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 5 is printed as 15.696 and taken as 14.696. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
