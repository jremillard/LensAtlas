# Miniature camera lens, 6 elements, 2.9 mm, f/2.4

- lens: US9256054B2/embodiment-2
- source: US9256054B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.4
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.9 mm at f/2.4,
with a half field of 38.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.432 | 0.35 | 1.535 / 55.7 | element 1, asphere |
| 2 | 1.837 | 0.04 | air | asphere |
| 3 | 1.831 | 0.262 | 1.544 / 55.9 | element 2, asphere |
| 4 | -63.211 | 0.01 | air | asphere |
| 5 | infinity | 0.04 | air | stop |
| 6 | 3.253 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.6 | 0.172 | air | asphere |
| 8 | 3.756 | 0.297 | 1.544 / 55.9 | element 4, asphere |
| 9 | 53.214 | 0.336 | air | asphere |
| 10 | -3.253 | 0.272 | 1.64 / 23.3 | element 5, asphere |
| 11 | -3.645 | 0.06 | air | asphere |
| 12 | 1.472 | 0.55 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.013 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.365 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.71401 | -1.0544E-01 | 6.8936E-02 | -5.927E-01 | 1.1552E+00 | -5.885E-01 | -9.0848E-02 | 0 |
| 2 | -3.6638 | -2.6709E-01 | -2.0489E-01 | 1.1635E+00 | 5.5052E-01 | -1.1539E+00 | -1.061E+00 | 0 |
| 3 | -1.0462 | -1.0947E-01 | -3.4312E-02 | 4.1311E-01 | 8.6387E-01 | 9.1481E-01 | -5.1813E+00 | 0 |
| 4 | 20 | -2.7722E-02 | 5.1444E-01 | -3.3604E+00 | 4.1145E+00 | 6.9217E+00 | -1.4299E+01 | 0 |
| 6 | 2.7895 | -3.0874E-01 | 7.9566E-01 | -1.935E+00 | -4.0312E+00 | 2.8716E+01 | -3.4413E+01 | 0 |
| 7 | -13.567 | 7.9743E-02 | 7.8692E-02 | -2.0136E+00 | 1.0172E+01 | -2.3327E+01 | 2.2195E+01 | 0 |
| 8 | 14.203 | -1.1935E-01 | -3.3032E-01 | 2.4263E+00 | -7.0765E+00 | 1.5016E+00 | 2.2485E+01 | -2.9628E+01 |
| 9 | 20 | 1.0198E-02 | -5.6977E-01 | 2.3399E+00 | -5.0747E+00 | 5.7132E+00 | -2.775E+00 | 0 |
| 10 | -6.1596 | 5.0489E-01 | -2.3597E+00 | 7.5032E+00 | -2.1311E+01 | 3.8084E+01 | -3.6923E+01 | 1.4388E+01 |
| 11 | -5.8119 | -2.6703E-01 | 1.6984E+00 | -5.4967E+00 | 8.9809E+00 | -8.1312E+00 | 3.7938E+00 | -6.9575E-01 |
| 12 | -32.411 | -4.8673E-01 | 3.1848E-01 | -6.9345E-02 | -2.0985E-03 | 2.9911E-03 | -2.5923E-04 | 0 |
| 13 | -6.9585 | -2.1665E-01 | 1.2255E-01 | -4.5888E-02 | 6.3163E-03 | 2.4616E-04 | -7.3938E-05 | -3.0691E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.32 | mm | 0.0746 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.28 | mm | 0.0262 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -64.77 | mm | 0.518 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10.44 | mm | 0.0835 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
