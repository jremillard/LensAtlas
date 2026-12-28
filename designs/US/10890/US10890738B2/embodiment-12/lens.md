# Miniature camera lens, 5 elements, 5.33 mm, f/2.47

- lens: US10890738B2/embodiment-12
- source: US10890738B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.33
- f_number: 2.47
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.33 mm at f/2.47, with a half field of 23 degrees.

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
- Half field: 23.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.415 | air | stop |
| 2 | 1.496 | 0.673 | 1.545 / 56.1 | element 1, asphere |
| 3 | -16.15 | 0.035 | air | asphere |
| 4 | -7.676 | 0.2 | 1.632 / 23.4 | element 2, asphere |
| 5 | 11.92 | 0.489 | air | asphere |
| 6 | infinity | 0.01 | air |  |
| 7 | -3.446 | 0.2 | 1.582 / 30.2 | element 3, asphere |
| 8 | -7.422 | 1.184 | air | asphere |
| 9 | -6.674 | 0.731 | 1.69 / 16.7 | element 4, asphere |
| 10 | -7.372 | 0.084 | air | asphere |
| 11 | 6.224 | 0.35 | 1.534 / 55.9 | element 5, asphere |
| 12 | 2.417 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0012623 | -7.1551E-03 | 1.8301E-02 | -4.6862E-02 | 4.1687E-02 | -9.381E-03 | -1.9049E-02 | 4.9434E-03 |
| 3 | 0 | -1.5326E-02 | 3.5565E-01 | -8.3022E-01 | 8.2449E-01 | -3.9985E-01 | 7.4728E-02 | 0 |
| 4 | 0 | 9.6958E-02 | 3.0121E-01 | -7.2599E-01 | 7.1978E-01 | -3.1063E-01 | 5.1902E-02 | 0 |
| 5 | 89.927 | 1.5034E-01 | -2.9353E-03 | 1.9945E-01 | -4.534E-01 | 6.1374E-01 | -2.4394E-01 | 0 |
| 7 | -66.694 | 3.9711E-02 | 3.6226E-01 | -5.6829E-01 | 6.0212E-01 | -2.218E-01 | 0 | 0 |
| 8 | 0 | 2.3596E-01 | -7.9012E-02 | 3.3389E-01 | -6.3769E-01 | 7.2678E-01 | -2.5574E-01 | 0 |
| 9 | 27.622 | 7.6308E-03 | -8.8173E-02 | 1.6647E-01 | -3.2254E-01 | 3.492E-01 | -2.0151E-01 | 4.8285E-02 |
| 10 | 16.636 | -1.1155E-01 | 1.7231E-01 | -1.5609E-01 | 5.9473E-02 | -3.2891E-03 | -3.4954E-03 | 6.5294E-04 |
| 11 | -1 | -5.0144E-01 | 5.2766E-01 | -3.2095E-01 | 6.8268E-02 | 3.9824E-02 | -3.0153E-02 | 7.5158E-03 |
| 12 | 0 | -3.9464E-01 | 3.6664E-01 | -2.8533E-01 | 1.6136E-01 | -6.1769E-02 | 1.4966E-02 | -2.0572E-03 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | -6.8915E-04 |
| 12 | 1.2068E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.33 | mm | 0.0213 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.36 | mm | 0.0589 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.25 | mm | 0.09 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -178.48 | mm | 1.43 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
