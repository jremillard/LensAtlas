# Miniature camera lens, 6 elements, 4.572 mm, f/1.6

- lens: US9442275B2/embodiment-2
- source: US9442275B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.572
- f_number: 1.6
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.572 mm at
f/1.6, with a half field of 40 degrees.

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
| 1 | infinity | -0.08107 | air | stop |
| 2 | 3.49938 | 0.444378 | 1.565 / 58 | element 1, asphere |
| 3 | 4.75712 | 0.167707 | air | asphere |
| 4 | 2.62366 | 0.382492 | 1.565 / 58 | element 2, asphere |
| 5 | 4.38977 | 0.744853 | air | asphere |
| 6 | -2.56449 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | -7.15818 | 0.108759 | air | asphere |
| 8 | 5.47393 | 2.036524 | 1.565 / 58 | element 4, asphere |
| 9 | -5.48949 | 0.552125 | air | asphere |
| 10 | 4.90133 | 0.6 | 1.565 / 58 | element 5, asphere |
| 11 | -2.2449 | 0.386979 | air | asphere |
| 12 | -6.44523 | 0.328736 | 1.565 / 54.5 | element 6, asphere |
| 13 | 1.58495 | 0.8 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.382555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -9.113506 | 2.48482E-02 | 1.78583E-03 | -2.12172E-03 | 9.8885E-04 | 0 | 0 |
| 3 | -47.615752 | -1.35223E-02 | 1.01746E-02 | -4.10422E-03 | 1.29268E-03 | 0 | 0 |
| 4 | -10.080163 | -2.71561E-02 | -1.05799E-02 | 1.70679E-03 | 1.05359E-04 | 0 | 0 |
| 5 | -1.779355 | -4.09948E-02 | -1.42668E-02 | 3.13075E-03 | -1.8998E-04 | 0 | 0 |
| 6 | 1.374078 | 2.91825E-02 | -1.141E-02 | 3.95588E-04 | 6.91389E-04 | 0 | 0 |
| 7 | 4.19442 | 4.10708E-03 | 8.47317E-04 | -3.69577E-04 | -8.1186E-05 | 0 | 0 |
| 8 | -48.781708 | -1.59373E-03 | -8.58368E-04 | 1.14046E-04 | -6.0951E-05 | 0 | 0 |
| 9 | 2.437829 | -2.39937E-02 | 1.51221E-03 | 2.33463E-04 | -4.26985E-05 | 0 | 0 |
| 10 | -4.851063 | -2.03035E-02 | -1.1807E-03 | 7.9282E-05 | 4.69609E-06 | -1.5214E-06 | -1.92662E-07 |
| 11 | -9.407283 | 4.67311E-03 | -4.89093E-04 | -5.23374E-05 | -3.6365E-06 | 1.19431E-07 | 9.81245E-08 |
| 12 | 0.267119 | 8.91534E-04 | 4.43036E-04 | -4.88599E-06 | -1.03781E-06 | -2.60696E-09 | -5.74474E-09 |
| 13 | -5.024131 | -7.74943E-03 | 3.20348E-04 | 5.86142E-06 | -1.87555E-06 | -2.20388E-08 | 2.00387E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5719 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 20.7058 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.6699 | mm | 0.0854 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.20381 | mm | 0.0496 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.18419 | mm | 0.0415 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.80166 | mm | 0.0224 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.21128 | mm | 0.0177 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00003 or the text next to it |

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
- **Doubtful value** `f_element3` (calculated -6.25521): printed focal lengths are for the 555 nm
  reference wavelength while the indices are d-line values (printed -6.204, d-line calc -6.255;
  high-dispersion element).
