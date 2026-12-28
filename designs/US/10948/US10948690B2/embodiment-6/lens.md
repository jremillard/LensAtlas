# Miniature camera lens, 5 elements, 7.24 mm, f/2.85

- lens: US10948690B2/embodiment-6
- source: US10948690B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.24
- f_number: 2.85
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 7.24 mm at f/2.85, with a half field of 19.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.847 | 1.092 | 1.534 / 55.9 | element 1, asphere |
| 2 | -2.227 | -0.154 | air | asphere |
| 3 | infinity | 0.231 | air | stop |
| 4 | -1.911 | 0.736 | 1.64 / 22.6 | element 2, asphere |
| 5 | -2.352 | 0.03 | air | asphere |
| 6 | -3.417 | 0.239 | 1.551 / 43.6 | element 3, asphere |
| 7 | 2.447 | 0.1 | air | asphere |
| 8 | infinity | 0.188 | air |  |
| 9 | 2.993 | 0.268 | 1.544 / 53 | element 4, asphere |
| 10 | 2.964 | 1.555 | air | asphere |
| 11 | -2.85 | 1.698 | 1.539 / 56 | element 5, asphere |
| 12 | -5.736 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.231 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.24292 | -8.0557E-04 | 4.6094E-03 | -1.4331E-02 | 1.3885E-02 | -7.3799E-03 | 1.2243E-03 | 8.4151E-05 |
| 2 | -8.9102 | 1.6031E-01 | -4.0384E-01 | 6.5521E-01 | -6.6603E-01 | 4.1088E-01 | -1.4063E-01 | 2.0575E-02 |
| 4 | -1.8823 | 2.9751E-01 | -6.3532E-01 | 1.0845E+00 | -1.2009E+00 | 8.1725E-01 | -3.0938E-01 | 4.9708E-02 |
| 5 | 2.0547 | 5.1366E-01 | -1.767E+00 | 5.1719E+00 | -8.8939E+00 | 8.9888E+00 | -4.89E+00 | 1.0931E+00 |
| 6 | 4.6698 | 2.7311E-01 | -1.2253E+00 | 4.6056E+00 | -8.9145E+00 | 9.6814E+00 | -5.5076E+00 | 1.281E+00 |
| 7 | -38.159 | -1.2049E-01 | 2.3923E-01 | -1.2245E-01 | -8.1054E-01 | 1.7331E+00 | -1.455E+00 | 5.0951E-01 |
| 9 | -49.104 | -2.3046E-01 | -2.1819E-01 | 2.0174E-01 | 1.1131E-01 | -1.1358E+00 | 1.7162E+00 | -7.6201E-01 |
| 10 | -37.363 | -5.8677E-02 | -2.2171E-01 | 4.1687E-01 | -4.5867E-01 | 4.1403E-01 | -1.8073E-01 | 2.0554E-02 |
| 11 | -5.9949 | -5.8643E-02 | 4.9969E-02 | -8.0554E-02 | 8.9935E-02 | -7.0215E-02 | 3.8135E-02 | -1.3818E-02 |
| 12 | -0.59619 | -6.0658E-02 | 5.0858E-02 | -3.8289E-02 | 1.7917E-02 | -5.1153E-03 | 8.2984E-04 | -5.92E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 3.0727E-03 | -3.1703E-04 |
| 12 | -1.0129E-06 | 2.8317E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.24 | mm | 0.029 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.09 | mm | 0.0167 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -45.74 | mm | 0.366 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 250.23 | mm | 2 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.23 | mm | 0.106 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
