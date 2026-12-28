# Miniature camera lens, 6 elements, 6.04 mm, f/2.69

- lens: US9857563B2/embodiment-4
- source: US9857563B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.04
- f_number: 2.69
- half_field_deg: 23.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.04 mm at f/2.69, with a half field of 23.6 degrees.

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
- Half field: 23.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.538 | air |  |
| 2 | 1.402 | 0.95 | 1.544 / 55.9 | element 1, asphere |
| 3 | -10.417 | 0.068 | air | asphere |
| 4 | -3.159 | 0.22 | 1.66 / 20.4 | element 2, asphere |
| 5 | -11.349 | 0.205 | air | stop, asphere |
| 6 | -79.372 | 0.274 | 1.639 / 23.5 | element 3, asphere |
| 7 | 3.577 | 0.317 | air | asphere |
| 8 | -29.987 | 0.296 | 1.66 / 20.4 | element 4, asphere |
| 9 | -5.791 | 0.04 | air | asphere |
| 10 | -4.597 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | 50948.077 | 1.193 | air | asphere |
| 12 | -3.453 | 0.762 | 1.544 / 55.9 | element 6, asphere |
| 13 | -16.596 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.26457 | 9.3476E-03 | -3.5431E-03 | 1.9851E-02 | -2.0895E-02 | 8.8661E-03 | 0 | 0 |
| 3 | 47.747 | 2.1279E-01 | -5.043E-01 | 6.6589E-01 | -4.0011E-01 | 8.036E-02 | 0 | 0 |
| 4 | -90 | 2.2047E-01 | -4.481E-01 | 6.1627E-01 | -2.2708E-01 | -1.45E-01 | 5.8793E-02 | 0 |
| 5 | 15.289 | 5.0024E-01 | -1.462E+00 | 4.5079E+00 | -8.3816E+00 | 9.7058E+00 | -4.9947E+00 | 0 |
| 6 | 24.03 | 3.6323E-02 | -6.346E-01 | 2.7155E+00 | -4.2966E+00 | 2.8678E+00 | 1.1037E+00 | -1.9722E+00 |
| 7 | -10.968 | -7.9371E-02 | -5.5805E-01 | 2.6966E+00 | -6.7198E+00 | 1.0992E+01 | -1.0589E+01 | 4.7382E+00 |
| 8 | -61.906 | -1.0285E-01 | -6.9297E-01 | -4.0509E-02 | 2.1208E+00 | -5.1283E+00 | 5.824E+00 | -1.8045E+00 |
| 9 | -88.802 | -5.2138E-01 | 2.1611E+00 | -8.8605E+00 | 1.8645E+01 | -2.1161E+01 | 1.2487E+01 | -2.915E+00 |
| 10 | 21 | -7.4742E-01 | 4.1361E+00 | -1.2287E+01 | 2.1316E+01 | -2.0966E+01 | 1.0563E+01 | -2.0395E+00 |
| 11 | 76.378 | -2.2669E-01 | 1.1924E+00 | -2.3389E+00 | 2.539E+00 | -1.6292E+00 | 5.7743E-01 | -8.7253E-02 |
| 12 | -40.573 | -2.3017E-01 | 2.5368E-01 | -1.5875E-01 | 6.0433E-02 | -1.3634E-02 | 1.6882E-03 | -8.8511E-05 |
| 13 | -35.331 | -1.6305E-01 | 1.0135E-01 | -3.4598E-02 | 4.6459E-03 | 3.7914E-04 | -2.0255E-04 | 1.9772E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.04 | mm | 0.0242 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.34 | mm | 0.0187 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.7 | mm | 0.0536 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.82 | mm | 0.0866 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.19 | mm | 0.0655 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
