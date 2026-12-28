# Miniature camera lens, 6 elements, 5.43 mm, f/2.6

- lens: US9417434B1/embodiment-7
- source: US9417434B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.43
- f_number: 2.6
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.43 mm at f/2.6, with a half field of 27.5 degrees.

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
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.262 | 1.191 | 1.535 / 56.3 | element 1, asphere |
| 2 | -16.107 | -0.031 | air | asphere |
| 3 | infinity | 0.301 | air | stop |
| 4 | -63.442 | 0.269 | 1.65 / 21.4 | element 2, asphere |
| 5 | 4.703 | 0.663 | air | asphere |
| 6 | -66.007 | 1.15 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.381 | 0.49 | air | asphere |
| 8 | -0.804 | 0.26 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.875 | 0.258 | air | asphere |
| 10 | 3.924 | 0.783 | 1.65 / 21.4 | element 5, asphere |
| 11 | 2.092 | 0.312 | air | asphere |
| 12 | -4.307 | 0.415 | 1.544 / 55.9 | element 6, asphere |
| 13 | -3.258 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.02747 | -6.8108E-03 | -3.9368E-03 | 8.747E-04 | -2.8673E-03 | 1.2838E-03 | -3.1687E-04 |
| 2 | -1 | -2.8828E-02 | 3.9041E-03 | -8.7414E-05 | -4.3409E-03 | 2.6285E-03 | -3.066E-04 |
| 4 | -50 | -3.3169E-02 | 5.4677E-02 | -2.4714E-02 | 9.9343E-03 | -5.2551E-03 | 3.1779E-03 |
| 5 | -19.396 | 6.3344E-03 | 4.3019E-02 | -1.179E-02 | -3.0491E-03 | 6.9705E-03 | -8.2555E-04 |
| 6 | -1 | -4.9689E-02 | -1.0108E-02 | 2.4009E-03 | -4.4825E-03 | -9.9832E-04 | 9.9886E-04 |
| 7 | 5.6024 | -3.4335E-02 | -8.7504E-03 | -2.7721E-03 | 9.8013E-04 | -7.3293E-04 | 4.1223E-04 |
| 8 | -2.2081 | 1.8335E-02 | -5.5665E-02 | 2.3173E-02 | -9.4115E-03 | 3.1226E-03 | -3.2523E-04 |
| 9 | -2.5208 | 2.8191E-02 | -3.1295E-02 | 1.1784E-02 | -1.3298E-03 | -3.0321E-04 | 6.1252E-05 |
| 10 | 1.9247 | -7.3774E-02 | 1.0722E-02 | -3.7324E-03 | 5.2242E-04 | 1.8578E-05 | -8.4158E-06 |
| 11 | -25.208 | -4.0467E-02 | -1.1065E-03 | 2.3545E-03 | -6.5147E-04 | 7.5664E-05 | -3.0847E-06 |
| 12 | -1.4997 | 2.2475E-03 | 3.3807E-03 | -1.1233E-03 | 3.8984E-05 | 1.8236E-05 | -1.4701E-06 |
| 13 | -90 | 4.0939E-02 | -9.9468E-03 | 9.2307E-04 | 1.4718E-06 | -7.4206E-06 | 4.1419E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.43 | mm | 0.0217 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.72 | mm | 0.0698 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 62.9 | mm | 0.503 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.29 | mm | 0.0663 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.58 | mm | 0.173 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
