# Miniature camera lens, 6 elements, 4.06 mm, f/2.15

- lens: US9279960B2/embodiment-7
- source: US9279960B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.15
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.06 mm at f/2.15, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.284 | air | stop |
| 2 | 1.69 | 0.616 | 1.57 / 57 | element 1, asphere |
| 3 | 20.184 | 0.053 | air | asphere |
| 4 | 3.124 | 0.18 | 1.66 / 20 | element 2, asphere |
| 5 | 1.86 | 0.692 | air | asphere |
| 6 | -63.505 | 0.299 | 1.66 / 20 | element 3, asphere |
| 7 | 28.945 | 0.211 | air | asphere |
| 8 | -3.533 | 0.401 | 1.57 / 57 | element 4, asphere |
| 9 | -4.28 | 0.05 | air | asphere |
| 10 | 19.499 | 0.752 | 1.57 / 57 | element 5, asphere |
| 11 | -88.302 | 0.05 | air | asphere |
| 12 | 1.557 | 0.8 | 1.57 / 57 | element 6, asphere |
| 13 | 1.451 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.89393 | -1.8268E-02 | -1.9705E-02 | 2.2302E-02 | -6.2155E-02 | 5.7357E-02 | -2.7041E-02 | 0 |
| 3 | -1 | 5.7053E-03 | 1.0203E-02 | -1.9756E-04 | -5.4348E-02 | 5.9614E-02 | -2.4544E-02 | 0 |
| 4 | -1 | -5.1438E-02 | 8.0476E-02 | -1.2866E-02 | -8.6134E-02 | 1.0167E-01 | -3.4813E-02 | 0 |
| 5 | -2.889 | -6.5785E-04 | 6.8381E-02 | 2.3556E-02 | -8.1402E-02 | 7.3324E-02 | -6.9998E-03 | 0 |
| 6 | -20 | -8.4019E-02 | -9.7969E-02 | 1.7443E-01 | -2.4446E-01 | 1.7211E-01 | -4.713E-02 | 2.9534E-03 |
| 7 | -1 | -4.9547E-02 | -1.1128E-01 | 1.7026E-01 | -1.4271E-01 | 5.9724E-02 | -4.4581E-03 | -1.9302E-03 |
| 8 | -0.88724 | -7.1687E-02 | 7.1146E-02 | -1.7992E-02 | 3.3787E-03 | -5.0036E-04 | -1.0062E-04 | 0 |
| 9 | 2.1241 | -1.0798E-01 | 9.3176E-02 | -7.822E-02 | 5.5664E-02 | -2.0247E-02 | 3.4519E-03 | -2.3267E-04 |
| 10 | -20 | 1.1496E-01 | -1.3373E-01 | 7.4071E-02 | -2.7691E-02 | 5.8036E-03 | -4.9026E-04 | 0 |
| 11 | -20 | 7.5613E-02 | -5.486E-02 | 1.4959E-02 | -2.4684E-03 | 1.9158E-04 | 3.9092E-06 | -1.2026E-06 |
| 12 | -3.5627 | -7.1326E-02 | -5.3845E-03 | 8.328E-03 | -1.9624E-03 | 2.1666E-04 | -1.1666E-05 | 2.3936E-07 |
| 13 | -1.351 | -1.2444E-01 | 3.6582E-02 | -9.5893E-03 | 1.9037E-03 | -2.3369E-04 | 1.5347E-05 | -4.1236E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.38 | mm | 0.059 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -30.09 | mm | 0.241 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -44.14 | mm | 0.353 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 28.09 | mm | 0.225 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 21.48 | mm | 0.172 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A16 of surfaces 5, 6, 7 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
