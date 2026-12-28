# Miniature camera lens, 5 elements, 3.66 mm, f/2.05

- lens: US9207435B2/embodiment-1
- source: US9207435B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.05
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.66 mm at f/2.05, with a half field of 38.8 degrees.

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
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.313 | air | stop |
| 2 | 1.311 | 0.57 | 1.544 / 55.9 | element 1, asphere |
| 3 | 11.816 | 0.055 | air | asphere |
| 4 | -11.228 | 0.251 | 1.64 / 23.3 | element 2, asphere |
| 5 | 6.402 | 0.366 | air | asphere |
| 6 | 7.335 | 0.266 | 1.64 / 23.3 | element 3, asphere |
| 7 | 9.729 | 0.54 | air | asphere |
| 8 | -12.373 | 0.363 | 1.64 / 23.3 | element 4, asphere |
| 9 | 31.023 | 0.07 | air | asphere |
| 10 | 1.998 | 0.922 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.496 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.225 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0098077 | -2.3323E-02 | 1.187E-01 | -3.7649E-01 | 5.2433E-01 | -3.9212E-01 | 2.8611E-02 | 0 |
| 3 | -1 | -7.7742E-02 | -2.5842E-01 | 1.1929E+00 | -2.2539E+00 | 1.9895E+00 | -7.0385E-01 | 0 |
| 4 | 4.7208 | -6.0424E-02 | 4.6781E-02 | 7.5647E-01 | -1.8375E+00 | 1.9821E+00 | -7.4115E-01 | 0 |
| 5 | 1.8728 | 1.8926E-02 | 2.1114E-01 | -1.7898E-02 | 3.2432E-02 | -2.8787E-01 | 5.3567E-01 | 0 |
| 6 | -18.917 | -1.7775E-01 | -2.5421E-01 | -8.659E-02 | 3.1521E+00 | -9.0201E+00 | 1.0258E+01 | -4.1666E+00 |
| 7 | -24.928 | -1.5324E-01 | 7.3889E-03 | -8.7548E-01 | 2.9868E+00 | -4.5338E+00 | 3.3158E+00 | -9.1257E-01 |
| 8 | -17.129 | 3.6368E-01 | -7.4219E-01 | 7.9032E-01 | -6.0328E-01 | 2.6133E-01 | -6.0577E-02 | 7.0919E-03 |
| 9 | -1 | 1.5016E-01 | -2.0451E-01 | 1.207E-01 | -5.8364E-02 | 2.0881E-02 | -4.1847E-03 | 3.3573E-04 |
| 10 | -1.088 | -3.8828E-01 | 2.5343E-01 | -1.0126E-01 | 2.6082E-02 | -4.1733E-03 | 3.769E-04 | -1.4698E-05 |
| 11 | -3.6899 | -1.7443E-01 | 1.088E-01 | -5.43E-02 | 1.7585E-02 | -3.368E-03 | 3.4142E-04 | -1.3985E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 44.65 | mm | 0.357 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.78 | mm | 0.11 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.88 | mm | 0.247 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
