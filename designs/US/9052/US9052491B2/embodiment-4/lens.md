# Miniature camera lens, 5 elements, 3.68 mm, f/1.9

- lens: US9052491B2/embodiment-4
- source: US9052491B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 1.9
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.68 mm at f/1.9, with a half field of
38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop |
| 2 | 1.306 | 0.612 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.883 | 0.035 | air | asphere |
| 4 | -35.91 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.694 | 0.384 | air | asphere |
| 6 | -11.327 | 0.328 | 1.64 / 23.3 | element 3, asphere |
| 7 | -8.476 | 0.447 | air | asphere |
| 8 | -8.004 | 0.401 | 1.64 / 23.3 | element 4, asphere |
| 9 | -17.639 | 0.072 | air | asphere |
| 10 | 1.927 | 0.786 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.43 | 0.255 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.531 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.24186 | -4.9053E-02 | 2.059E-01 | -5.8945E-01 | 7.5749E-01 | -4.0653E-01 | 0 | 0 |
| 3 | -23.581 | -1.4428E-01 | 9.4878E-02 | 5.9792E-01 | -1.5585E+00 | 1.4021E+00 | -4.5626E-01 | 0 |
| 4 | -90 | -1.1657E-01 | 1.8968E-01 | 6.1591E-01 | -1.8818E+00 | 1.8913E+00 | -6.02E-01 | 0 |
| 5 | -5.8244 | 6.8048E-03 | 4.4766E-01 | -1.3999E+00 | 3.392E+00 | -4.4344E+00 | 2.5825E+00 | 0 |
| 6 | 18.332 | -1.5822E-01 | 3.2306E-02 | -1.6804E+00 | 7.553E+00 | -1.5872E+01 | 1.6131E+01 | -6.2299E+00 |
| 7 | -1 | -7.4429E-02 | -2.6255E-01 | -6.7776E-02 | 1.4277E+00 | -2.7338E+00 | 2.2394E+00 | -6.4504E-01 |
| 8 | -1 | 3.5604E-01 | -7.5381E-01 | 7.58E-01 | -5.742E-01 | 2.5108E-01 | -5.1088E-02 | 3.97E-03 |
| 9 | -1.0008 | 1.9903E-01 | -2.6454E-01 | 1.4842E-01 | -5.4414E-02 | 1.4271E-02 | -2.3343E-03 | 1.6311E-04 |
| 10 | -2.0153 | -3.4464E-01 | 2.1562E-01 | -7.7302E-02 | 1.7566E-02 | -2.4797E-03 | 1.9874E-04 | -6.9048E-06 |
| 11 | -5.3673 | -1.3753E-01 | 7.1525E-02 | -3.3095E-02 | 1.05E-02 | -2.0184E-03 | 2.089E-04 | -8.7935E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.64 | mm | 0.0211 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 50.37 | mm | 0.403 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -23.28 | mm | 0.186 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -23.11 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
