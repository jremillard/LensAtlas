# Miniature camera lens, 6 elements, 4.567 mm, f/2.4

- lens: US9348114B2/table-12
- source: US9348114B2
- example: Table 12, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.567
- f_number: 2.4
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO.LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.567 mm at
f/2.4, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.25646 | air | stop |
| 2 | 1.8681 | 0.795632 | 1.55 / 56.5 | element 1, asphere |
| 3 | 7.43656 | 0.395869 | air | asphere |
| 4 | -2.37135 | 0.3 | 1.64 / 23.3 | element 2, asphere |
| 5 | -4.80223 | 0.05 | air | asphere |
| 6 | 14.35145 | 0.471207 | 1.565 / 58 | element 3, asphere |
| 7 | -5.34067 | 0.05 | air | asphere |
| 8 | 7.32868 | 0.3 | 1.514 / 56.8 | element 4, asphere |
| 9 | 4.68469 | 0.717965 | air | asphere |
| 10 | -17.2249 | 0.426529 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.12553 | 0.8286 | air | asphere |
| 12 | -2.63552 | 0.3 | 1.583 / 30.2 | element 6, asphere |
| 13 | 5.27993 | 0.4 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.173824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.137748 | 2.34852E-02 | -3.82599E-03 | 1.17417E-02 | -1.00391E-02 | 0 | 0 |
| 3 | 5.477354 | -1.22926E-02 | -3.01644E-02 | 5.50823E-03 | -1.92556E-02 | 0 | 0 |
| 4 | -3.540541 | 1.21579E-02 | -6.08856E-02 | 3.03345E-02 | -1.30415E-02 | 0 | 0 |
| 5 | -49.999998 | 1.31131E-03 | 2.87494E-03 | 2.78772E-03 | 9.37523E-03 | 0 | 0 |
| 6 | -3.791064 | -1.50183E-02 | -4.47163E-03 | 4.58034E-03 | 8.10034E-04 | 0 | 0 |
| 7 | 0.283189 | 6.91832E-03 | -1.87602E-03 | 2.21338E-03 | 1.03394E-03 | 0 | 0 |
| 8 | -49.389846 | -1.69831E-02 | 1.93845E-03 | 6.55558E-04 | -6.26094E-05 | 0 | 0 |
| 9 | -32.176759 | -1.586E-02 | 4.25313E-05 | -4.61431E-04 | 1.04429E-04 | 0 | 0 |
| 10 | 14.077961 | -2.39761E-03 | -7.30547E-03 | -4.77328E-04 | 1.78972E-04 | -2.13845E-05 | -3.0345E-05 |
| 11 | -11.462744 | -1.38475E-02 | -1.69941E-03 | -1.89888E-04 | -1.0715E-05 | 2.04281E-05 | -6.69976E-07 |
| 12 | 0.075252 | -2.25431E-02 | -4.19947E-03 | 2.64139E-03 | 1.35659E-04 | -1.221E-04 | 1.16307E-05 |
| 13 | -37.581096 | -3.12228E-02 | 4.01892E-03 | -3.77452E-04 | -3.4353E-05 | 9.98866E-06 | -7.29028E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5669 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.431 | mm | 0.0354 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.783 | mm | 0.0623 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.985 | mm | 0.0559 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -26.413 | mm | 0.211 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.971 | mm | 0.0478 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.003 | mm | 0.024 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.832 | mm | 0.0766 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- **Doubtful value** `f_element1` (calculated 4.31714): printed 4.431, table gives 4.317.
- **Doubtful value** `f_element2` (calculated -7.69009): printed -7.783, table gives -7.690.
- **Doubtful value** `f_element5` (calculated 5.89663): printed 5.971, table gives 5.897.
- **Doubtful value** `f_element6` (calculated -2.97393): printed -3.003, table gives -2.974.
- **Doubtful value** `ih` (calculated 3.91953): the printed height is that without distortion.
