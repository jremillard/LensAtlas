# Miniature camera lens, 6 elements, 5.19 mm, f/3.6

- lens: US8432619B2/embodiment-8
- source: US8432619B2
- example: Embodiment 8, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.19
- f_number: 3.6
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.19 mm at f/3.6, with a
half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1389 | 1.387 | 1.53 / 55.8 | element 1, asphere |
| 2 | 7.6923 | 0.11 | air | asphere |
| 3 | 1.54916 | 0.29 | 1.607 / 26.6 | element 2, asphere |
| 4 | 0.93815 | 0.537 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 3.8704 | 1.012 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.82007 | 0.446 | air | asphere |
| 8 | 2.84161 | 0.41 | 1.614 / 25.6 | element 4, asphere |
| 9 | 1.82763 | 0.385 | air | asphere |
| 10 | -11.607 | 0.469 | 1.544 / 55.9 | element 5, asphere |
| 11 | -26.0324 | 0.475 | air | asphere |
| 12 | -3.3393 | 0.8 | 1.535 / 56.3 | element 6, asphere |
| 13 | -82.346 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.201627 | -1.4782E-02 | -3.00634E-03 | -6.8105E-04 | 2.58515E-04 | -1.30588E-05 | 3.89694E-07 | 0 |
| 2 | -1.60589 | -4.13255E-02 | 8.50792E-03 | -1.89317E-03 | 6.85204E-04 | 0 | 0 | 0 |
| 3 | 0.0608136 | -1.16386E-01 | 4.30151E-02 | -8.66876E-03 | 3.21226E-03 | 0 | 0 | 0 |
| 4 | 0.0271227 | -1.84635E-01 | 9.86011E-02 | -2.20227E-01 | 2.59529E-01 | 0 | 0 | 0 |
| 6 | 6.88666 | -5.39E-02 | -3.58016E-02 | 4.53456E-02 | -4.60229E-02 | -1.32863E-02 | 0 | 0 |
| 7 | 0.156433 | -1.38086E-01 | 6.64627E-02 | -5.0886E-02 | 6.53913E-03 | 0 | 0 | 0 |
| 8 | -1.69825 | -2.68907E-01 | 6.39777E-02 | -8.85537E-02 | 9.59904E-02 | -5.2562E-02 | 1.33136E-02 | 0 |
| 9 | 0.024846 | -1.84557E-01 | 1.58526E-02 | 3.37702E-02 | -3.23282E-02 | 1.39418E-02 | -2.35732E-03 | 0 |
| 10 | -3.15902 | -1.21306E-02 | -1.58836E-02 | 5.53684E-03 | 2.42608E-03 | 1.09416E-03 | -9.76233E-04 | 1.3198E-04 |
| 11 | 93.6317 | 3.35084E-03 | -3.03184E-02 | 7.73372E-03 | -2.49323E-04 | 1.89101E-05 | 0 | 0 |
| 12 | -0.234846 | 6.23188E-02 | -9.728E-04 | -5.65763E-03 | 1.84885E-03 | -2.24846E-04 | 0 | 0 |
| 13 | 0 | -1.01425E-01 | 1.49459E-02 | 6.8069E-03 | -2.3847E-03 | 2.41515E-04 | -8.91324E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.19 | mm | 0.0208 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.05 | mm | 0.0724 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.77 | mm | 0.0382 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.86 | mm | 0.0789 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -38.94 | mm | 0.312 | printed | TABLE-US-00022 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.53 | mm | 0.0522 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: conic constants,
  aspheric terms.
