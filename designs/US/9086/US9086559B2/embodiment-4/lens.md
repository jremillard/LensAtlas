# Miniature camera lens, 5 elements, 2.66 mm, f/2.2

- lens: US9086559B2/embodiment-4
- source: US9086559B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, optical imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.66 mm at f/2.2, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.279 | 0.328 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.253 | 0.236 | air | asphere |
| 4 | 4.645 | 0.296 | 1.544 / 55.9 | element 2, asphere |
| 5 | 9.988 | 0.107 | air | asphere |
| 6 | 25.753 | 0.222 | 1.543 / 56.5 | element 3, asphere |
| 7 | -68.397 | 0.33 | air | asphere |
| 8 | -1.11 | 0.469 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.595 | 0.08 | air | asphere |
| 10 | 2.776 | 0.477 | 1.634 / 23.8 | element 5, asphere |
| 11 | 0.792 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.1821 | 3.9889E-01 | -5.0708E-01 | 6.7577E-01 | -7.4494E-01 | -1.9498E-01 | 1.3416E-01 | 0 |
| 3 | 1.0265 | -8.1548E-02 | -3.5305E-01 | 3.0859E-01 | -2.6797E-01 | -2.8897E+00 | 1.1015E+00 | 0 |
| 4 | -9.1396 | -3.6646E-01 | 1.9921E-01 | -2.1035E+00 | -1.027E+00 | 4.7506E+00 | -3.0842E+00 | 2.6001E-08 |
| 5 | 2 | -6.6684E-01 | 5.8616E-01 | -2.864E+00 | 2.6962E+00 | -3.1251E-01 | 2.5124E+00 | 2.2773E-01 |
| 6 | 2 | -5.3606E-01 | -5.9357E-01 | 8.7171E-01 | -1.8701E+00 | 2.4161E+00 | 9.6405E-01 | 0 |
| 7 | 2 | 6.074E-02 | -1.349E+00 | 6.4385E+00 | -1.7937E+01 | 2.9191E+01 | -2.6324E+01 | 1.0034E+01 |
| 8 | -1.1616 | -1.1345E-02 | 4.6987E-01 | -1.5237E-01 | -3.1326E-01 | 1.9599E-01 | -7.4406E-02 | 0 |
| 9 | -2.6718 | -5.2487E-01 | 9.6823E-01 | -1.5015E+00 | 1.8957E+00 | -1.0813E+00 | 1.7475E-01 | 0 |
| 10 | 0.22082 | -2.8418E-01 | 2.3537E-01 | -1.7646E-01 | 8.2748E-02 | -2.3562E-02 | 2.8993E-03 | 0 |
| 11 | -6.0658 | -1.7122E-01 | 1.4653E-01 | -9.0667E-02 | 3.3076E-02 | -6.7279E-03 | 5.7796E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.86 | mm | 0.0389 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.65 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.46 | mm | 0.276 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.82 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
