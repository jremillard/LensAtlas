# Miniature camera lens, 5 elements, 6.83 mm, f/2.82

- lens: US9864165B2/embodiment-3
- source: US9864165B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.83
- f_number: 2.82
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 6.83 mm at f/2.82, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.666 | 0.907 | 1.544 / 55.9 | element 1, asphere |
| 2 | -39.891 | 0.1 | air | asphere |
| 3 | infinity | -0.003 | air | stop |
| 4 | -53.624 | 0.419 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.706 | 0.62 | air | asphere |
| 6 | 6.62 | 0.385 | 1.639 / 23.5 | element 3, asphere |
| 7 | 39.183 | 0.443 | air | asphere |
| 8 | -6.274 | 0.322 | 1.544 / 55.9 | element 4, asphere |
| 9 | -23.638 | 0.88 | air | asphere |
| 10 | -3.072 | 0.993 | 1.535 / 55.7 | element 5, asphere |
| 11 | -17.008 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.9409 | 1.2613E-01 | -7.0846E-02 | 7.6069E-02 | -7.2492E-02 | 4.0424E-02 | -9.0161E-03 |
| 2 | 90 | -1.1935E-01 | 2.9595E-01 | -4.2127E-01 | 4.2057E-01 | -2.3221E-01 | 4.9965E-02 |
| 4 | -90 | -1.6818E-01 | 5.2275E-01 | -8.4007E-01 | 9.492E-01 | -6.0538E-01 | 1.5469E-01 |
| 5 | 5.6216 | -9.2844E-02 | 2.6593E-01 | -3.2143E-01 | 2.8766E-01 | -1.289E-01 | -1.6472E-02 |
| 6 | -9.5323 | -7.2783E-02 | 1.8173E-03 | 1.7073E-01 | -1.0773E-01 | 1.8381E-02 | 0 |
| 7 | -65.512 | -1.1246E-01 | 1.8395E-02 | 8.1164E-02 | 1.3559E-02 | -2.064E-02 | 0 |
| 8 | 15.038 | -9.8141E-02 | -1.7138E-01 | 2.5567E-01 | -4.069E-02 | -6.6785E-02 | 2.5663E-02 |
| 9 | 38.511 | -3.1008E-02 | -1.2248E-01 | 2.0483E-01 | -1.2192E-01 | 3.2118E-02 | -3.2369E-03 |
| 10 | 1.4128 | -6.2818E-02 | 2.0714E-02 | -1.2015E-02 | 1.0757E-02 | -3.5659E-03 | 3.8077E-04 |
| 11 | 57.218 | -8.2969E-02 | 2.6804E-02 | -9.7695E-03 | 2.9969E-03 | -5.1384E-04 | 3.5057E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.83 | mm | 0.0273 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.41 | mm | 0.0993 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.8 | mm | 0.126 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.19 | mm | 0.0575 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
