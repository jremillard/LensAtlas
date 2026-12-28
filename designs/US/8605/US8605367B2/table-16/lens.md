# Miniature camera lens, 5 elements, 2.02 mm, f/2.6

- lens: US8605367B2/table-16
- source: US8605367B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 2.02 mm at f/2.6, with a
half field of 32 degrees.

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
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 0.9694 | 0.422 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.94577 | 0.074 | air | asphere |
| 4 | -2.14276 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | 1.93961 | 0.11 | air | asphere |
| 6 | -41.6667 | 0.23 | 1.607 / 26.6 | element 3, asphere |
| 7 | -9.061 | 0.069 | air | asphere |
| 8 | -2.57691 | 0.333 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.48959 | 0.071 | air | asphere |
| 10 | 26.6869 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.49882 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.02928 | 4.56223E-02 | -1.34802E+00 | 6.98202E+00 | -5.56299E+01 | -2.53397E+00 | 0 | 0 |
| 3 | -7.19179 | -6.48788E-01 | -5.56573E+00 | 2.2402E+01 | -8.60553E+01 | 1.56329E+02 | 0 | 0 |
| 4 | -10.5752 | -9.82703E-01 | -4.47908E+00 | 5.66662E+00 | 4.80708E+01 | 4.80671E+00 | 0 | 0 |
| 5 | -1.26181 | -2.35388E-01 | -3.27249E+00 | 6.90037E+00 | -3.06647E+01 | 4.78919E+01 | 0 | 0 |
| 6 | -1 | -2.30477E-01 | -1.41763E+00 | 2.08242E-01 | -9.15961E+00 | -1.56873E+01 | 0 | 0 |
| 7 | -90 | -3.28324E-01 | -1.20568E-01 | 6.11105E-01 | 4.46156E+00 | 5.23448E+00 | 0 | 0 |
| 8 | 16.3184 | 2.27547E-01 | -1.30821E-02 | 4.25529E+01 | -3.9088E+02 | 1.70151E+03 | -3.78314E+03 | 3.37394E+03 |
| 9 | -3.56595 | -2.18615E-01 | 1.24248E+00 | 1.80507E+01 | -4.68216E+01 | -3.13293E+01 | 1.78742E+02 | -1.34256E+02 |
| 10 | 1 | -1.87254E+00 | 7.75672E+00 | -1.80649E+01 | 2.79381E+01 | -2.76111E+01 | 1.54082E+01 | -3.75279E+00 |
| 11 | -6.43482 | -1.23303E+00 | 3.81229E+00 | -8.6205E+00 | 1.2814E+01 | -1.20991E+01 | 6.4994E+00 | -1.50274E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.00808 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.02 | mm | 0.152 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.05 | mm | 0.0084 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.94 | mm | 0.00752 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
