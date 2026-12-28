# Miniature camera lens, 6 elements, 6.1 mm, f/2.23

- lens: US9726857B2/embodiment-6
- source: US9726857B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.23
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.1 mm at f/2.23, with a half field of 22.4 degrees.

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
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.65 | air | stop |
| 2 | 1.735 | 1.244 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.747 | 0.05 | air | asphere |
| 4 | -42.502 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.436 | 0.05 | air | asphere |
| 6 | 2.84 | 0.28 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.314 | 0.735 | air | asphere |
| 8 | 35.286 | 0.28 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.686 | 0.206 | air | asphere |
| 10 | -3.363 | 0.34 | 1.639 / 23.5 | element 5, asphere |
| 11 | -3.589 | 0.305 | air | asphere |
| 12 | 3.628 | 0.614 | 1.639 / 23.5 | element 6, asphere |
| 13 | 4.8 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.833 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.21702 | -1.0567E-02 | 2.1052E-02 | -5.7491E-02 | 7.3458E-02 | -5.3025E-02 | 1.9989E-02 | -3.1967E-03 |
| 3 | -8.8681 | -1.9046E-01 | 5.2434E-01 | -7.3043E-01 | 6.2212E-01 | -3.2186E-01 | 9.0264E-02 | -1.0081E-02 |
| 4 | -90 | -2.8245E-01 | 7.3202E-01 | -1.0249E+00 | 8.9174E-01 | -4.7157E-01 | 1.3435E-01 | -1.4232E-02 |
| 5 | 0.26828 | -1.4732E-01 | 2.6295E-01 | -3.2461E-01 | 2.1809E-01 | -6.9822E-02 | -9.8E-03 | 1.108E-02 |
| 6 | -2.8095 | -2.6793E-02 | -2.0693E-02 | 2.2285E-03 | -1.5008E-02 | -3.93E-03 | 0 | 0 |
| 7 | -0.61153 | 9.0442E-04 | 9.1173E-02 | -2.5411E-01 | 4.4494E-01 | -4.0791E-01 | 1.8867E-01 | -3.1121E-02 |
| 8 | -90 | -1.6956E-01 | 1.7129E-01 | -4.4622E-01 | 8.0148E-01 | -7.5357E-01 | 3.5542E-01 | -6.6293E-02 |
| 9 | -90 | 8.1436E-02 | -3.1562E-02 | -2.2799E-01 | 4.3806E-01 | -3.5251E-01 | 1.3565E-01 | -2.0577E-02 |
| 10 | -88.179 | -1.9743E-01 | 7.4894E-01 | -1.1991E+00 | 1.1283E+00 | -6.2312E-01 | 1.8645E-01 | -2.3459E-02 |
| 11 | 2.8303 | -1.4546E-01 | 3.1016E-01 | -2.2718E-01 | 9.7856E-02 | -1.6984E-02 | -2.1277E-03 | 8.0872E-04 |
| 12 | -34.319 | -2.2522E-01 | 1.7874E-01 | -8.025E-02 | 2.3186E-02 | -4.7649E-03 | 7.0964E-04 | -5.5612E-05 |
| 13 | -13.097 | -1.6064E-01 | 9.7712E-02 | -4.4608E-02 | 1.5078E-02 | -3.5419E-03 | 4.8806E-04 | -2.9109E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.96 | mm | 0.0397 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -24.65 | mm | 0.197 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.59 | mm | 0.0607 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -203.46 | mm | 1.63 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.3 | mm | 0.154 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
