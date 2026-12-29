# Camera lens, 12 elements, 30.909 mm, f/4.29

- lens: US5748383A/embodiment-2
- source: US5748383A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.909
- f_number: 4.29
- half_field_deg: 35.47
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements and 2 aspheric surfaces. The focal length is 30.909 mm at f/4.29, with a half field of
35.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.47 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.7793 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -57.2345 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -125.1163 | 0.6059 | air |  |
| 4 | -195.941 | 0.9694 | 1.8042 / 46.51 | element 3 |
| 5 | 13.2476 | 4.2412 | air |  |
| 6 | 18.8668 | 3.8776 | 1.71736 / 29.5 | element 4 |
| 7 | -49.1158 | 1.2118 | air |  |
| 8 | -37.2068 | 0.9694 | 1.835 / 42.97 | element 5 |
| 9 | 88.7773 | 7.9183 | air |  |
| 10 | 329.7999 | 1.8176 | 1.62041 / 60.35 | element 6 |
| 11 | -23.9894 | 1.2118 | air |  |
| 12 | infinity | 3.5538 | air | stop |
| 13 | -16.446 | 3.0294 | 1.48749 / 70.45 | element 7 |
| 14 | -16.2558 | 0.9694 | 1.84666 / 23.83 | element 8 |
| 15 | -36.9396 | 0.1212 | air |  |
| 16 | 41.2706 | 2.4235 | 1.5168 / 64.2 | element 9, asphere |
| 17 | -15.1786 | 17.904 | air | asphere |
| 18 | -41.3062 | 3.0221 | 1.80518 / 25.46 | element 10 |
| 19 | -23.3882 | 1.2214 | air |  |
| 20 | -101.1149 | 1.2118 | 1.8042 / 46.51 | element 11 |
| 21 | 717.9226 | 5.4529 | air |  |
| 22 | -15.5913 | 1.4541 | 1.835 / 42.97 | element 12 |
| 23 | -100.8166 | 7.4449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.41981E-05 | 3.35268E-07 | -1.70549E-08 | 1.57922E-10 |
| 17 | 0 | 4.25633E-05 | 1.4173E-07 | -2.1656E-09 | -5.1087E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.9085 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.4454 | mm | 0.0298 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 9, 12, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
