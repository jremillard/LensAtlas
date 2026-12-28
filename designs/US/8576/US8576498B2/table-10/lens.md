# Miniature camera lens, 5 elements, 3.94 mm, f/2.9

- lens: US8576498B2/table-10
- source: US8576498B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.9
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.94 mm at f/2.9, with a half field of
31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.220683 | 0.611 | 1.535 / 56.3 | element 1, asphere |
| 2 | -11.032079 | 0.08 | air | asphere |
| 3 | infinity | -0.01 | air | stop |
| 4 | 3.461312 | 0.383 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.56539 | 0.24 | air | asphere |
| 6 | -6.543694 | 0.843 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.599168 | 0.29 | air | asphere |
| 8 | -39.366986 | 0.545 | 1.607 / 26.6 | element 4, asphere |
| 9 | 13.982833 | 0.469 | air | asphere |
| 10 | 3.629229 | 0.723 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.590994 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.816535 | 1.37426E-02 | 8.18924E-03 | -8.11353E-03 | 3.19571E-02 | -2.73626E-02 | 0 | 0 |
| 2 | -20 | 1.99005E-02 | 3.42759E-02 | -1.40477E-02 | -1.71251E-01 | 1.47055E-01 | 0 | 0 |
| 4 | -5.11018 | -1.3003E-01 | 9.27777E-02 | -1.50886E-01 | -2.12746E-02 | 8.65661E-02 | 0 | 0 |
| 5 | -0.130008 | -1.77328E-01 | 5.69218E-02 | -4.42934E-02 | -7.32451E-02 | 1.5495E-01 | 0 | 0 |
| 6 | 20 | -8.03876E-02 | -2.81603E-01 | 7.84469E-01 | -2.0491E+00 | 1.51126E+00 | 0 | 0 |
| 7 | -1.31275 | -1.29542E-01 | -7.01553E-02 | 2.03122E-02 | 1.07048E-02 | -4.67978E-02 | 0 | 0 |
| 8 | -6179.68 | -4.27384E-02 | -6.70726E-02 | 7.67598E-02 | -2.11536E-02 | -1.29295E-02 | 7.10019E-03 | 0 |
| 9 | 46.8711 | -2.67319E-02 | -3.74279E-02 | 7.28292E-02 | -4.63053E-02 | 1.23774E-02 | -1.03624E-03 | 0 |
| 10 | -2.78126 | -2.38073E-01 | 3.64501E-02 | 1.7573E-02 | -3.61504E-03 | -2.58914E-03 | -3.57369E-04 | 2.06443E-04 |
| 11 | -4.78155 | -1.1325E-01 | 3.37049E-02 | -6.8467E-03 | 4.18856E-04 | 4.19982E-05 | -1.27808E-05 | 8.046E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.89 | mm | 0.0391 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.92 | mm | 0.135 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
