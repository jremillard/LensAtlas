# Miniature camera lens, 5 elements, 5.08 mm, f/2.9

- lens: US9606325B2/embodiment-3
- source: US9606325B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.9
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.08 mm at f/2.9, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.553 | 0.839 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.873 | 0.035 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 5.571 | 0.31 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.765 | 0.3 | air | asphere |
| 6 | -8.277 | 0.303 | 1.544 / 55.9 | element 3, asphere |
| 7 | 369.206 | 0.805 | air | asphere |
| 8 | -7.257 | 0.753 | 1.65 / 21.4 | element 4, asphere |
| 9 | -4.363 | 0.316 | air | asphere |
| 10 | 4.155 | 0.385 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.052 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.28838 | 8.9569E-03 | 8.1189E-03 | -1.2786E-02 | 1.4857E-02 | -5.7151E-03 | -4.9413E-07 |
| 2 | 11.264 | 8.8839E-02 | -1.5658E-01 | 2.313E-01 | -1.7662E-01 | 4.6514E-02 | 0 |
| 4 | -38.314 | 3.7159E-02 | -1.5375E-01 | 3.1005E-01 | -2.501E-01 | 5.3982E-02 | 0 |
| 5 | -2.8771 | 7.1919E-03 | 9.8105E-02 | -1.5419E-01 | 5.1974E-01 | -3.5229E-01 | 0 |
| 6 | 23.292 | 7.4449E-02 | -1.6791E-02 | 4.7332E-02 | 2.4351E-01 | -2.206E-01 | 0 |
| 7 | -72.365 | 8.7165E-02 | -2.0551E-03 | 5.7558E-03 | 1.2434E-01 | -1.0606E-01 | 0 |
| 8 | 26.616 | 4.3791E-04 | -4.2937E-02 | 1.075E-02 | -2.0614E-03 | 1.4755E-03 | 0 |
| 9 | -4.8247 | 6.9575E-03 | -4.6976E-02 | 2.7827E-02 | -9.6692E-03 | 1.5017E-03 | 0 |
| 10 | -3.3435 | -1.6008E-01 | 2.6391E-02 | 1.5389E-02 | -8.4088E-03 | 1.1477E-03 | 0 |
| 11 | -0.60734 | -2.1257E-01 | 7.815E-02 | -2.4218E-02 | 5.3444E-03 | -8.1693E-04 | 5.4979E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.46 | mm | 0.0197 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.11 | mm | 0.0329 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.87 | mm | 0.119 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.27 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.96 | mm | 0.0637 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
