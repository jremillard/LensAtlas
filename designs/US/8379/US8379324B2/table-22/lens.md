# Miniature camera lens, 5 elements, 4.43 mm, f/2.6

- lens: US8379324B2/table-22
- source: US8379324B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.43
- f_number: 2.6
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.43 mm at f/2.6, with a half field of
32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.261 | air | stop |
| 2 | 1.48092 | 0.544 | 1.544 / 55.9 | element 1, asphere |
| 3 | 81.2722 | 0.053 | air | asphere |
| 4 | 5.0483 | 0.263 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.95796 | 0.477 | air | asphere |
| 6 | -6.1675 | 0.497 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.7732 | 0.355 | air | asphere |
| 8 | -4.1165 | 1.018 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.09987 | 0.347 | air | asphere |
| 10 | -0.96179 | 0.335 | 1.544 / 55.9 | element 5, asphere |
| 11 | -17.2117 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.286 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.479847 | 2.6897E-02 | 2.12348E-02 | -1.35494E-02 | 4.2963E-02 | -3.08309E-02 | 1.47229E-02 | 0 |
| 3 | 0 | 4.28222E-02 | -1.24274E-02 | 3.15467E-02 | -4.50252E-02 | 1.79904E-02 | -1.63474E-02 | 0 |
| 4 | -5 | 7.93145E-03 | 1.73523E-02 | -2.53967E-02 | 5.24752E-02 | -1.13257E-01 | 1.5618E-02 | 0 |
| 5 | -1.28734 | 2.31891E-02 | 6.5889E-02 | 2.38277E-02 | -4.81567E-03 | 1.75175E-02 | 1.20738E-03 | 0 |
| 6 | -5 | -1.0361E-01 | 5.14651E-02 | -1.2347E-01 | 8.45489E-02 | 1.24324E-02 | 3.12046E-02 | 0 |
| 7 | -3.68087 | -1.51522E-01 | 4.70183E-02 | -8.12518E-02 | 5.53698E-02 | -3.26902E-02 | 1.64786E-02 | 0 |
| 8 | 10.0645 | -1.51042E-01 | 4.63751E-02 | -1.21211E-03 | -1.20053E-02 | 1.10281E-02 | -4.95565E-03 | 0 |
| 9 | -0.798743 | 6.84111E-02 | -1.71058E-02 | 3.25058E-02 | -1.23175E-02 | 1.07314E-03 | 1.1061E-04 | 0 |
| 10 | -1.58165 | 1.21321E-01 | -4.27485E-02 | 7.52027E-03 | -6.438E-04 | 5.80897E-05 | -4.05881E-06 | -4.2949E-08 |
| 11 | -1 | 1.66915E-02 | -1.50486E-02 | 2.34732E-03 | -1.79566E-05 | -3.22185E-05 | -2.36412E-06 | 8.19756E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.43 | mm | 0.0177 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.09 | mm | 0.0407 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.64 | mm | 0.133 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.89 | mm | 0.0151 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
