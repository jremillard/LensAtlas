# Miniature camera lens, 6 elements, 2.93 mm, f/2.3

- lens: US9256054B2/embodiment-8
- source: US9256054B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.93
- f_number: 2.3
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.93 mm at f/2.3,
with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.654 | 0.328 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.378 | 0.135 | air | asphere |
| 3 | infinity | -0.1 | air | stop |
| 4 | 1.984 | 0.28 | 1.544 / 55.9 | element 2, asphere |
| 5 | 10.102 | 0.05 | air | asphere |
| 6 | 1.673 | 0.24 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.227 | 0.2 | air | asphere |
| 8 | -22.124 | 0.342 | 1.53 / 55.8 | element 4, asphere |
| 9 | -2.119 | 0.351 | air | asphere |
| 10 | -1.574 | 0.298 | 1.65 / 21.4 | element 5, asphere |
| 11 | -1.893 | 0.035 | air | asphere |
| 12 | 1.743 | 0.551 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.002 | 0.4 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.5523 | -1.2458E-01 | -3.1126E-02 | -3.1958E-01 | 8.6527E-01 | -8E-01 | 2.4605E-01 | 0 |
| 2 | -5.954 | -2.4774E-01 | -4.0416E-01 | 1.3576E+00 | 1.3522E-01 | -3.8953E+00 | 3.4663E+00 | 0 |
| 4 | 3.30376 | 5.5346E-02 | -2.4096E-01 | 3.0831E-01 | 1.9566E+00 | -4.4133E+00 | 1.924E+00 | 0 |
| 5 | -6.2567 | 3.9079E-02 | 2.2635E-01 | -2.3247E+00 | 4.0103E+00 | -1.253E+00 | -1.0644E+00 | 0 |
| 6 | -2.0859 | -4.3556E-01 | -1.6282E-02 | -9.1492E-01 | -1.1127E+00 | 1.0512E+01 | -9.4051E+00 | 0 |
| 7 | -3.4971 | -1.1844E-01 | 2.1052E-01 | -2.7519E+00 | 9.8667E+00 | -1.5998E+01 | 1.083E+01 | 0 |
| 8 | -60.751 | 8.5888E-02 | -1.764E-02 | 1.4117E+00 | -3.3976E+00 | -2.6092E-01 | 8.5725E+00 | -8.3759E+00 |
| 9 | -1.1654 | 4.5497E-02 | -5.1903E-01 | 2.6879E+00 | -5.01E+00 | 5.2499E+00 | -2.3536E+00 | 0 |
| 10 | -9.3926 | 3.6404E-01 | -2.4955E+00 | 8.6608E+00 | -2.2681E+01 | 3.776E+01 | -3.4557E+01 | 1.279E+01 |
| 11 | -36.114 | -5.6605E-01 | 2.0714E+00 | -5.6365E+00 | 8.9988E+00 | -8.103E+00 | 3.7721E+00 | -7.0561E-01 |
| 12 | -36.306 | -5.2148E-01 | 3.0761E-01 | -6.6314E-02 | 1.0139E-04 | 3.8114E-03 | 2.603E-04 | -5.0645E-04 |
| 13 | -6.7479 | -2.2968E-01 | 1.3984E-01 | -5.8197E-02 | 8.8858E-03 | 2.823E-04 | -1.0305E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.93 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.12 | mm | 0.073 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.4 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.79 | mm | 0.182 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.95 | mm | 0.0476 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
