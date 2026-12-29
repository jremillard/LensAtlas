# Camera lens, 13 elements, 7.92 mm, f/2.8

- lens: US7068440B1/example-2
- source: US7068440B1
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.92
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Photo Imaging, Inc. from the patent "Variable magnification optical
system". It has 13 elements and 4 aspheric surfaces. The focal length is 7.92 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 4.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.841 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 20.838 | 4.355 | air |  |
| 3 | infinity | 15.445 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 50.752 | 2.41 | 1.497 / 81.61 | element 2 |
| 6 | -53.687 | 0.1 | air |  |
| 7 | 22.01 | 2.548 | 1.497 / 81.61 | element 3 |
| 8 | -126.047 | 1.029 | air |  |
| 9 | -77.552 | 0.8 | 1.8061 / 40.72 | element 4 |
| 10 | 9.329 | 2.898 | air | asphere |
| 11 | -13.208 | 0.8 | 1.72916 / 54.67 | element 5 |
| 12 | 10.389 | 2.28 | 1.84666 / 23.78 | element 6 |
| 13 | -36.359 | 14.294 | air |  |
| 14 | infinity | 0.1 | air | stop |
| 15 | 19.62 | 1.586 | 1.6935 / 53.34 | element 7 |
| 16 | -65.325 | 0.1 | air | asphere |
| 17 | infinity | 8.509 | air |  |
| 18 | infinity | 1.279 | air |  |
| 19 | -33.561 | 1.884 | 1.48749 / 70.44 | element 8 |
| 20 | -8.781 | 0.8 | 1.84666 / 23.78 | element 9 |
| 21 | -19.545 | 14.255 | air |  |
| 22 | 31.181 | 3.551 | 1.63854 / 55.45 | element 10 |
| 23 | -25.439 | 0.1 | air |  |
| 24 | 15.532 | 4.334 | 1.48749 / 70.44 | element 11 |
| 25 | -19.181 | 9.816 | 1.83481 / 42.72 | element 12 |
| 26 | 12.295 | 1 | air |  |
| 27 | 10.049 | 2.422 | 1.62017 / 24.01 | element 13, asphere |
| 28 | 18.823 | 1.386 | air | asphere |
| 29 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 30 | infinity | 0.5 | air |  |
| 31 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 32 | infinity | 1.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -3.0504146E-05 | -8.710954E-07 | 6.1640122E-08 | -8.1344166E-10 | 0 |
| 16 | 0 | 9.5693369E-06 | 3.8981932E-07 | 9.7560606E-09 | -3.4077716E-09 | 1.1688253E-10 |
| 27 | 0 | -1.6102072E-04 | -3.8127423E-06 | 1.9142668E-08 | -1.549014E-08 | 1.3511561E-10 |
| 28 | 0 | -1.212619E-04 | 1.2411844E-06 | -6.6858332E-07 | -1.0013489E-08 | 3.7722472E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.92 | mm | 0.0317 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this height.
