# Miniature camera lens, 7 elements, 4.2 mm, f/1.8

- lens: US10838173B2/embodiment-5
- source: US10838173B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
imaging apparatus and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 4.2 mm at f/1.8, with a half field of 39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.347 | air | stop |
| 2 | 2.238 | 0.53 | 1.545 / 56 | element 1, asphere |
| 3 | 129.041 | 0.04 | air | asphere |
| 4 | 2.025 | 0.23 | 1.645 / 22.4 | element 2, asphere |
| 5 | 1.389 | 0.42 | air | asphere |
| 6 | infinity | 0.132 | air |  |
| 7 | -15.077 | 0.296 | 1.544 / 56 | element 3, asphere |
| 8 | -5.652 | 0.04 | air | asphere |
| 9 | -24.589 | 0.815 | 1.544 / 56 | element 4, asphere |
| 10 | -4.474 | 0.143 | air | asphere |
| 11 | -1.382 | 0.328 | 1.665 / 20.4 | element 5, asphere |
| 12 | -2.257 | 0.04 | air | asphere |
| 13 | 1.593 | 0.427 | 1.544 / 56 | element 6, asphere |
| 14 | 3.372 | 0.601 | air | asphere |
| 15 | 1.853 | 0.375 | 1.546 / 54.5 | element 7, asphere |
| 16 | 1.138 | 0.55 | air | asphere |
| 17 | infinity | 0.285 | 1.517 / 64.2 |  |
| 18 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1559 | 1.0919E-02 | -1.2524E-02 | 3.2473E-02 | -4.3062E-02 | 3.0185E-02 | -8.3539E-03 | 0 |
| 3 | 90 | -2.7227E-04 | 6.3556E-02 | -9.9493E-02 | 7.2577E-02 | -2.2066E-02 | 2.9292E-04 | 0 |
| 4 | -6.1361 | -5.107E-02 | 1.0328E-01 | -1.4527E-01 | 1.1369E-01 | -4.558E-02 | 5.4037E-03 | 0 |
| 5 | -3.9539 | 1.8752E-02 | -3.2847E-03 | 2.9537E-02 | -4.5327E-02 | 3.275E-02 | -9.35E-03 | 0 |
| 7 | -90 | -1.5859E-02 | -1.9089E-02 | -4.6037E-03 | 2.7955E-02 | -2.6462E-02 | 8.3186E-03 | 0 |
| 8 | -90 | -7.8014E-02 | 3.8578E-02 | -1.8391E-03 | 2.0013E-02 | -2.122E-02 | 5.2558E-03 | 0 |
| 9 | 1.6178 | -3.2325E-02 | -3.8123E-02 | 1.0788E-01 | -7.5178E-02 | 2.3377E-02 | -2.7531E-03 | 0 |
| 10 | 2.3284 | -2.296E-02 | -1.7494E-01 | 2.5976E-01 | -1.6307E-01 | 4.8033E-02 | -5.2392E-03 | 0 |
| 11 | -9.6017 | -1.9011E-01 | 1.7842E-01 | -4.779E-02 | -2.2058E-02 | 1.9994E-02 | -5.3736E-03 | 5.041E-04 |
| 12 | -0.30263 | -9.9587E-02 | 2.1667E-01 | -1.7584E-01 | 8.1197E-02 | -2.0344E-02 | 2.5659E-03 | -1.2767E-04 |
| 13 | -13.474 | 1.201E-01 | -1.0202E-01 | 3.4714E-02 | -8.5679E-03 | 1.3607E-03 | -9.3379E-05 | 6.7672E-07 |
| 14 | -0.29606 | 9.7245E-02 | -9.3221E-02 | 3.2941E-02 | -7.0203E-03 | 9.3745E-04 | -7.1995E-05 | 2.3715E-06 |
| 15 | -10.665 | -1.3607E-01 | 1.9801E-02 | 6.0145E-03 | -2.3549E-03 | 3.2703E-04 | -2.1339E-05 | 5.4192E-07 |
| 16 | -4.3278 | -1.1433E-01 | 3.9075E-02 | -1.025E-02 | 1.7712E-03 | -1.7404E-04 | 8.8751E-06 | -1.8554E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.17 | mm | 0.0334 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8 | mm | 0.064 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.44 | mm | 0.132 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.91 | mm | 0.0793 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.31 | mm | 0.0505 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.12 | mm | 0.041 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.64 | mm | 0.0531 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
