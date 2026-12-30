# Zoom lens, 8 elements, 39.299 to 110.993 mm, f/4.76 to 10.9

- lens: US6480342B1/embodiment-2
- source: US6480342B1
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.299 to 110.993
- f_number: 4.76 to 10.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 39.299 to 110.993 mm at f/4.76 to 10.9. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d15 |
|---|---|---|---|---|
| 1 | 39.299 | 4.76 | 13.14 | 9.28341 |
| 2 | 69.972 | 7.6 | 5.66 | 36.20429 |
| 3 | 110.993 | 10.9 | 2.11 | 72.30549 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 700 | 1.26 | 1.7 / 48.08 | element 1 |
| 2 | 46.971 | 0.5 | air |  |
| 3 | 27.843 | 2 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 29.081 | 3.18 | air |  |
| 5 | 55.992 | 2.02 | 1.62004 / 36.26 | element 3 |
| 6 | 14.459 | 7.37 | 1.56384 / 60.7 | element 4 |
| 7 | -14.459 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -161.432 | 0.24 | 1.5254 / 51.81 | element 5, asphere |
| 10 | -497.273 | 1.39 | 1.60738 / 56.81 | element 6 |
| 11 | 27.997 | 0.25 | air |  |
| 12 | 25.914 | 3.77 | 1.54814 / 45.79 | element 7 |
| 13 | -53.395 | 4.64 | air |  |
| 14 | -10.842 | 1.53 | 1.6968 / 55.53 | element 8 |
| 15 | -46.155 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.015 | -1.11124E-04 | -8.20145E-07 | 4.07899E-09 | -2.21819E-10 | 2.41621E-12 |
| 9 | 309.033 | 6.65118E-05 | 1.75447E-07 | 1.25145E-08 | -1.87071E-10 | 1.25257E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.299 | mm | 0.157 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 69.972 | mm | 0.28 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 110.993 | mm | 0.444 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text lost two minus signs in powers of ten: A10 of surface 3 is read as -2.21819 x 10^-10 and
  A4 of surface 9 as 6.65118 x 10^-5. Only then is the image sharp.
- The zoom table prints 111.993 for the longest focal length, the heading 110.993. The spaces give
  111.08.
- The table was read by an AI from the text of the patent and traced before it was taken.
