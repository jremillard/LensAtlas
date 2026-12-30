# Miniature camera lens, 6 elements, 5.64 mm, f/2.76

- lens: US9726857B2/embodiment-4
- source: US9726857B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.64
- f_number: 2.76
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 5.64 mm at f/2.76, with a half field of 21.7 degrees.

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
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.451 | air | stop |
| 2 | 1.415 | 0.768 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.702 | 0.039 | air | asphere |
| 4 | 10.138 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.047 | 0.42 | air | asphere |
| 6 | 22.16 | 0.27 | 1.544 / 55.9 | element 3, asphere |
| 7 | 6.44 | 0.808 | air | asphere |
| 8 | -1.82 | 0.462 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.835 | 0.076 | air | asphere |
| 10 | -7.89 | 0.35 | 1.53 / 55.8 | element 5, asphere |
| 11 | -5.142 | 0.368 | air | asphere |
| 12 | -3.381 | 0.35 | 1.544 / 55.9 | element 6, asphere |
| 13 | 80.989 | 0.6 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.15073 | 1.4642E-02 | -6.777E-03 | 3.4777E-02 | -3.6521E-02 | 2.0143E-02 | 0 |
| 3 | 19.375 | 1.074E-02 | 1.5971E-01 | -3.2804E-01 | 3.4322E-01 | -1.4485E-01 | 0 |
| 4 | -49.081 | -9.2295E-02 | 3.7743E-01 | -6.5307E-01 | 6.7728E-01 | -3.1982E-01 | 0 |
| 5 | -0.513 | -5.4122E-02 | 3.894E-01 | -5.2162E-01 | 8.0347E-01 | -4.61E-01 | 0 |
| 6 | 25.942 | 1.0154E-01 | 9.0921E-02 | 1.2872E-02 | 4.4461E-02 | -7.9466E-02 | 0 |
| 7 | 8.5348 | 1.1837E-01 | 1.0854E-01 | -1.6226E-01 | 3.1892E-01 | -2.0711E-01 | 0 |
| 8 | 0 | -2.1207E-03 | -3.369E-02 | -8.0584E-03 | 8.1617E-03 | 5.8784E-03 | -8.4192E-03 |
| 9 | 0 | -3.6662E-02 | 2.0063E-03 | 9.3315E-04 | -2.6258E-04 | 2.8218E-04 | 8.5362E-04 |
| 10 | 30.885 | -8.573E-02 | -3.588E-02 | -8.3046E-03 | 2.412E-02 | -5.1175E-03 | 0 |
| 11 | -11.23 | 6.7516E-05 | -6.9422E-02 | 1.7778E-02 | 4.7569E-03 | -1.7338E-03 | 0 |
| 12 | -11.827 | -1.1807E-01 | 8.6359E-02 | -4.6432E-02 | 1.2504E-02 | -1.1675E-03 | 0 |
| 13 | -44.06 | -1.4347E-01 | 8.2253E-02 | -3.6962E-02 | 1.043E-02 | -1.9011E-03 | 1.7305E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.64 | mm | 0.0226 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.06 | mm | 0.0325 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.79 | mm | 0.134 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 31.66 | mm | 0.253 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.68 | mm | 0.213 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 9, 10 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
