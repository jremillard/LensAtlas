# Miniature camera lens, 7 elements, 3.7 mm, f/1.72

- lens: US10627600B2/embodiment-3
- source: US10627600B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 1.72
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal
length is 3.7 mm at f/1.72, with a half field of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.946 | 0.324 | 1.545 / 56.1 | element 1, asphere |
| 2 | 3.928 | 0.049 | air | asphere |
| 3 | infinity | 0.14 | air | stop |
| 4 | 4.721 | 0.596 | 1.544 / 56 | element 2, asphere |
| 5 | -3.35 | 0.03 | air | asphere |
| 6 | 3.367 | 0.24 | 1.669 / 19.5 | element 3, asphere |
| 7 | 1.846 | 0.478 | air | asphere |
| 8 | 4.729 | 0.267 | 1.669 / 19.5 | element 4, asphere |
| 9 | 3.892 | 0.165 | air | asphere |
| 10 | -4.271 | 0.658 | 1.544 / 56 | element 5, asphere |
| 11 | -1.256 | 0.03 | air | asphere |
| 12 | 9.571 | 0.33 | 1.566 / 37.4 | element 6, asphere |
| 13 | 4.21 | 0.354 | air | asphere |
| 14 | 1.909 | 0.369 | 1.534 / 55.9 | element 7, asphere |
| 15 | 0.984 | 0.8 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.191 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.49938 | -7.4707E-02 | 1.0997E-03 | -3.8021E-02 | 3.6889E-02 | -8.7982E-03 | 0 | 0 |
| 2 | -5.3093 | -1.0863E-01 | -3.4731E-02 | 7.2587E-02 | -3.0546E-02 | 8.4068E-03 | 0 | 0 |
| 4 | 2.3435 | -7.5575E-02 | -3.9785E-02 | 7.6134E-02 | -2.581E-02 | -4.4951E-03 | 0 | 0 |
| 5 | -35.318 | -1.1679E-01 | 9.3688E-02 | -1.0322E-01 | 5.6974E-02 | -1.5616E-02 | 0 | 0 |
| 6 | 4.3362 | -1.3269E-01 | 1.2744E-01 | -1.5509E-01 | 6.7556E-02 | -8.586E-03 | 0 | 0 |
| 7 | 0.41146 | -1.8079E-01 | 1.7479E-01 | -1.8949E-01 | 9.4704E-02 | -2.175E-02 | 7.2002E-04 | 0 |
| 8 | 6.6589 | -1.7288E-01 | 1.0423E-01 | -1.5627E-01 | 1.3901E-01 | -6.8433E-02 | 1.2914E-02 | 0 |
| 9 | 2.2631 | -2.2913E-01 | 2.4867E-01 | -2.9974E-01 | 2.0853E-01 | -7.9469E-02 | 1.273E-02 | 0 |
| 10 | -2.0103 | -1.8121E-01 | 4.5214E-01 | -5.7128E-01 | 4.4767E-01 | -2.0472E-01 | 5.0606E-02 | -5.3152E-03 |
| 11 | -1.0831 | 1.0856E-01 | -1.6881E-01 | 1.8934E-01 | -1.3432E-01 | 6.7134E-02 | -1.8533E-02 | 1.9994E-03 |
| 12 | -99 | 2.4601E-01 | -4.1763E-01 | 3.2356E-01 | -1.4948E-01 | 4.1485E-02 | -6.7818E-03 | 5.1556E-04 |
| 13 | 1.2834 | 1.2571E-01 | -2.8574E-01 | 2.0235E-01 | -7.6983E-02 | 1.6202E-02 | -1.7606E-03 | 7.6848E-05 |
| 14 | -5.7009 | -2.2999E-01 | 4.1868E-02 | 1.0594E-02 | -4.9313E-03 | 7.4408E-04 | -5.1503E-05 | 1.3751E-06 |
| 15 | -3.3791 | -1.8198E-01 | 9.0926E-02 | -2.7974E-02 | 5.3177E-03 | -6.0849E-04 | 3.8262E-05 | -1.0098E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.39 | mm | 0.155 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.7 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.53 | mm | 0.0522 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.71 | mm | 0.302 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.58 | mm | 0.109 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.42 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
