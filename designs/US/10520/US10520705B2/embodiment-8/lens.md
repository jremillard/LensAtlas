# Miniature camera lens, 6 elements, 5.57 mm, f/1.85

- lens: US10520705B2/embodiment-8
- source: US10520705B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.57
- f_number: 1.85
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 5.57 mm at f/1.85, with a half field of 40.1 degrees.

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
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.674 | air | stop |
| 2 | 1.933 | 0.959 | 1.545 / 56.1 | element 1, asphere |
| 3 | 7.506 | 0.13 | air | asphere |
| 4 | 10.884 | 0.292 | 1.671 / 19.3 | element 2, asphere |
| 5 | 4.304 | 0.41 | air | asphere |
| 6 | 10.068 | 0.382 | 1.584 / 28.2 | element 3, asphere |
| 7 | 8.329 | 0.304 | air | asphere |
| 8 | 7.259 | 0.356 | 1.614 / 26 | element 4, asphere |
| 9 | 8.639 | 0.518 | air | asphere |
| 10 | 22.105 | 0.682 | 1.544 / 56 | element 5, asphere |
| 11 | -2.125 | 0.307 | air | asphere |
| 12 | -4.845 | 0.467 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.142 | 0 | air | asphere |
| 14 | infinity | 0.6 | air |  |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.577 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12144 | 3.1039E-03 | -7.3393E-03 | 1.5449E-02 | -1.4499E-02 | 6.5029E-03 | -1.2028E-03 | 0 |
| 3 | 14.988 | -5.4785E-02 | 3.7492E-02 | -1.7757E-02 | 4.0917E-03 | -6.6789E-04 | 0 | 0 |
| 4 | 41.079 | -8.6476E-02 | 1.0885E-01 | -6.7129E-02 | 2.6973E-02 | -6.6833E-03 | 9.1229E-04 | 0 |
| 5 | 8.1569 | -5.1698E-02 | 6.8429E-02 | -1.4711E-02 | -1.207E-02 | 7.6807E-03 | 0 | 0 |
| 6 | -69.3 | -7.2808E-02 | 4.6954E-02 | -5.8242E-02 | 3.7306E-02 | -1.4307E-02 | 1.7886E-03 | 0 |
| 7 | 28.218 | -1.0461E-01 | 5.703E-02 | -3.712E-02 | -1.1595E-02 | 2.7537E-02 | -1.5306E-02 | 2.92E-03 |
| 8 | -9.381 | -1.2813E-01 | 6.9861E-02 | -5.0606E-02 | 2.7736E-02 | -9.2557E-03 | 1.0535E-03 | 5.0355E-05 |
| 9 | -1.3265 | -1.1365E-01 | 4.3143E-02 | -2.3931E-02 | 1.2949E-02 | -3.6019E-03 | 4.5951E-04 | -2.1368E-05 |
| 10 | 45.693 | 3.827E-03 | -3.4139E-02 | 1.6044E-02 | -5.6726E-03 | 1.4436E-03 | -2.0165E-04 | 1.1268E-05 |
| 11 | -5.9828 | 3.0113E-02 | -4.3573E-02 | 2.5978E-02 | -9.2633E-03 | 2.1903E-03 | -3.4195E-04 | 3.3171E-05 |
| 12 | -3.2097 | -1.0563E-01 | 3.9422E-02 | -4.6536E-03 | -2.8931E-04 | 1.5537E-04 | -2.0782E-05 | 1.4342E-06 |
| 13 | -13.706 | -7.2134E-02 | 3.079E-02 | -9.1266E-03 | 1.7961E-03 | -2.3645E-04 | 2.0232E-05 | -1.0576E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 2.054E-07 | -3.3169E-08 |
| 11 | -1.7766E-06 | 3.951E-08 |
| 12 | -5.2181E-08 | 7.9413E-10 |
| 13 | 3.0234E-08 | -3.5861E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.57 | mm | 0.0223 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.81 | mm | 0.0865 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -89.79 | mm | 0.718 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 67.43 | mm | 0.539 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.6 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.72 | mm | 0.0218 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
