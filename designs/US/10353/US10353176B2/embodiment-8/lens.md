# Wide-angle lens, 6 elements, 2.03 mm, f/2.05

- lens: US10353176B2/embodiment-8
- source: US10353176B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.05
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.03 mm at f/2.05, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.065 | air | stop |
| 2 | -5.935 | 0.349 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.049 | 0.054 | air | asphere |
| 4 | 3.815 | 0.28 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.033 | -0.12 | air | asphere |
| 6 | infinity | 0.15 | air |  |
| 7 | 11.684 | 0.21 | 1.66 / 20.4 | element 3, asphere |
| 8 | 3.452 | 0.239 | air | asphere |
| 9 | -1.912 | 0.835 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.703 | 0.03 | air | asphere |
| 11 | -15.804 | 0.3 | 1.66 / 20.4 | element 5, asphere |
| 12 | 3.272 | 0.03 | air | asphere |
| 13 | 0.787 | 0.32 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.525 | 0.5 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.8147E-01 | -5.9666E-01 | 2.9147E+00 | -9.5408E+00 | 0 | 0 | 0 |
| 3 | -14.67 | -1.1302E+00 | -5.9362E-01 | 6.5746E+00 | -1.2908E+01 | 0 | 0 | 0 |
| 4 | -33.73 | -6.9593E-01 | -1.3599E+00 | -2.5688E-01 | 2.0539E+01 | -5.3538E+01 | 0 | 0 |
| 5 | -8.3084 | 3.4498E-01 | -5.4598E+00 | 2.0249E+01 | -3.8241E+01 | 2.5537E+01 | 0 | 0 |
| 7 | -86.338 | -1.7166E-01 | -3.2609E+00 | 1.6997E+01 | -4.0117E+01 | 4.4005E+01 | -1.739E+01 | 0 |
| 8 | -17.03 | -3.4921E-01 | 1.7689E-01 | 8.7606E-01 | -2.6779E+00 | 3.0703E+00 | -1.6719E+00 | 3.651E-01 |
| 9 | -13.125 | -2.4362E-01 | 4.1783E-01 | -4.3965E-02 | -3.9533E-01 | 3.6842E-01 | -1.3124E-01 | 0 |
| 10 | -2.0568 | -1.2983E-01 | -8.2622E-02 | 4.632E-01 | -8.7985E-01 | 8.1057E-01 | -3.28E-01 | 4.7227E-02 |
| 11 | -1 | 1.6556E-01 | -4.8674E-02 | -2.462E-01 | 3.0172E-01 | -1.6409E-01 | 4.2353E-02 | -4.1203E-03 |
| 12 | -29.894 | 2.6357E-01 | -3.6537E-01 | 2.402E-01 | -9.7678E-02 | 2.3993E-02 | -3.1709E-03 | 1.6907E-04 |
| 13 | -3.0326 | -1.5685E-01 | 2.6482E-02 | -3.2741E-02 | 2.8337E-02 | -9.2099E-03 | 1.3186E-03 | -7.0755E-05 |
| 14 | -2.83 | -1.5825E-01 | 7.2407E-02 | -3.3717E-02 | 1.1658E-02 | -2.4976E-03 | 2.8502E-04 | -1.2938E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7162.76 | mm | 57.3 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.48 | mm | 0.0198 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.5 | mm | 0.06 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.64 | mm | 0.0131 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.09 | mm | 0.0407 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated 7362.35): element 1 is almost afocal (7162.76),
  rounded data give 7362; too coarse.
