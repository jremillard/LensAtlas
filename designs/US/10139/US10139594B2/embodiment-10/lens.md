# Camera lens, 4 elements, 11.67 mm, f/2.92

- lens: US10139594B2/embodiment-10
- source: US10139594B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.67
- f_number: 2.92
- half_field_deg: 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 11.67 mm at f/2.92, with a half field of 13.5 degrees.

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
- Half field: 13.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 4.417 | 2.083 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.124 | 0.101 | air | asphere |
| 4 | -11.236 | 2.291 | 1.639 / 23.5 | element 2, asphere |
| 5 | 8.398 | 0.337 | air | asphere |
| 6 | 7.062 | 1.536 | 1.639 / 23.3 | element 3, asphere |
| 7 | 14.459 | 0.375 | air | asphere |
| 8 | -2.377 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.178 | 1.218 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 3.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44382 | -5.0428E-03 | 6.8887E-04 | -1.918E-03 | 1.2796E-03 | -4.9902E-04 | 9.7185E-05 | -7.3094E-06 |
| 3 | 4.543 | -3.7025E-03 | -1.6214E-03 | 1.2022E-03 | -2.9248E-04 | 4.9006E-05 | -4.3008E-06 | 0 |
| 4 | 13.524 | 7.8445E-03 | -9.7043E-04 | 1.1473E-03 | -9.1823E-05 | -7.9944E-06 | 3.2462E-07 | 0 |
| 5 | -72.49 | -6.3297E-03 | 2.2843E-04 | 5.6314E-04 | 7.6268E-05 | 7.1215E-05 | 0 | 0 |
| 6 | -16.787 | -4.1289E-02 | 3.2944E-03 | -4.6385E-03 | 2.7307E-03 | -6.563E-04 | 4.4849E-05 | 0 |
| 7 | 41.836 | -4.1111E-02 | 1.9819E-02 | -5.8949E-03 | 1.1371E-03 | -1.2023E-04 | -5.7579E-07 | 0 |
| 8 | -0.16263 | -1.1584E-02 | 5.9866E-02 | -2.8981E-02 | 6.6006E-03 | -3.471E-04 | -9.1332E-05 | 9.9742E-06 |
| 9 | 0.20153 | 7.5542E-03 | 2.5464E-02 | -1.2484E-02 | 1.9587E-03 | 1.1513E-04 | -5.0596E-05 | 2.9767E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.67 | mm | 0.0467 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.35 | mm | 0.0428 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.2 | mm | 0.0576 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20 | mm | 0.16 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.07 | mm | 0.0886 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
