# Miniature camera lens, 5 elements, 3.04 mm, f/2.3

- lens: US8717688B2/embodiment-1
- source: US8717688B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.3
- half_field_deg: 36.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.04 mm at f/2.3, with a half field
of 36.6 degrees.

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
- Half field: 36.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.132 | air | stop |
| 2 | 1.362 | 0.511 | 1.544 / 55.9 | element 1, asphere |
| 3 | 325.338 | 0.218 | air | asphere |
| 4 | -1.286 | 0.252 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.36 | 0.133 | air | asphere |
| 6 | 2.03 | 0.325 | 1.544 / 55.9 | element 3, asphere |
| 7 | -40.316 | 0.409 | air | asphere |
| 8 | -0.968 | 0.327 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.154 | 0.233 | air | asphere |
| 10 | 1.532 | 0.558 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.038 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.328 | 2.2511E-02 | 1.8294E-01 | -1.2247E+00 | 2.9496E+00 | -4.0863E+00 | 1.3267E+00 |
| 3 | -1 | -1.3282E-01 | -2.765E-01 | 2.7559E-01 | -1.4279E+00 | 2.204E+00 | -1.1185E+00 |
| 4 | -2.1432 | 6.0044E-02 | 8.16E-02 | -7.1508E-01 | 9.5105E-01 | 7.3476E-01 | -7.7139E-01 |
| 5 | 4.0807 | 3.7575E-03 | 5.7773E-01 | -8.3978E-01 | -7.9688E-02 | 1.7537E+00 | -1.2358E+00 |
| 6 | -11.12 | -2.1144E-01 | 4.3259E-01 | -1.6824E+00 | 4.1298E+00 | -7.1344E+00 | 4.1876E+00 |
| 7 | -20 | -7.8272E-02 | -3.622E-01 | 1.1927E+00 | -1.8874E+00 | 9.6507E-01 | 4.6798E-02 |
| 8 | -1.3297 | 6.0388E-03 | -4.1092E-01 | 5.2337E-01 | 9.5559E-01 | -1.4911E+00 | 5.0431E-01 |
| 9 | -2.727 | -3.1369E-01 | 5.5034E-01 | -9.7581E-01 | 1.3898E+00 | -9.0385E-01 | 2.0468E-01 |
| 10 | -16.956 | -1.7264E-01 | -1.5042E-04 | 9.1191E-02 | -8.8919E-02 | 3.4931E-02 | -4.7059E-03 |
| 11 | -4.848 | -1.6786E-01 | 1.3013E-01 | -8.3338E-02 | 3.209E-02 | -7.1485E-03 | 6.898E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.42 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.86 | mm | 0.231 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.93 | mm | 0.0794 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
