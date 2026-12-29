# Camera lens, 13 elements, 30.895 mm, f/4.25

- lens: US5748383A/embodiment-4
- source: US5748383A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.895
- f_number: 4.25
- half_field_deg: 35.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements and one aspheric surface. The focal length is 30.895 mm at f/4.25, with a half field of
35.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.78 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.5313 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -48.9895 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -94.5796 | 0.6059 | air |  |
| 4 | 25.0213 | 0.9694 | 1.6968 / 55.48 | element 3, asphere |
| 5 | 11.816 | 3.7959 | air |  |
| 6 | -50.3337 | 1.3329 | 1.835 / 42.97 | element 4 |
| 7 | 13.3518 | 2.7871 | 1.80518 / 25.46 | element 5 |
| 8 | 82.1339 | 0.1212 | air |  |
| 9 | 22.7845 | 1.9388 | 1.60342 / 38.02 | element 6 |
| 10 | 109.4243 | 6.9291 | air |  |
| 11 | -114.0073 | 1.6965 | 1.835 / 42.97 | element 7 |
| 12 | -21.7264 | 0.9694 | air |  |
| 13 | infinity | 3.5723 | air | stop |
| 14 | -13.539 | 0.9694 | 1.8061 / 33.27 | element 8 |
| 15 | 19.3508 | 3.0294 | 1.5168 / 64.2 | element 9 |
| 16 | -15.8192 | 0.1212 | air |  |
| 17 | 44.1555 | 2.9082 | 1.60738 / 56.71 | element 10 |
| 18 | -16.9571 | 18.4427 | air |  |
| 19 | -68.1265 | 3.2718 | 1.76182 / 26.55 | element 11 |
| 20 | -21.937 | 0.4028 | air |  |
| 21 | -77.4049 | 1.2118 | 1.835 / 42.97 | element 12 |
| 22 | 302.933 | 5.156 | air |  |
| 23 | -14.583 | 1.4541 | 1.835 / 42.97 | element 13 |
| 24 | -134.763 | 7.67378 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.7552 | -3.58895E-05 | -1.58119E-08 | -2.36594E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.8947 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 7.6737 | mm | 0.0307 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 3, 10, 13, 18 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
