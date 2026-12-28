# Miniature camera lens, 6 elements, 3.44 mm, f/2.25

- lens: US9201216B2/embodiment-8
- source: US9201216B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.25
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.44 mm at f/2.25, with a half field of 38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.087 | air | stop |
| 2 | 2.197 | 0.24 | 1.535 / 56.3 | element 1, asphere |
| 3 | 2.064 | 0.101 | air | asphere |
| 4 | 1.34 | 0.338 | 1.535 / 56.3 | element 2, asphere |
| 5 | 1.713 | 0.156 | air | asphere |
| 6 | 4.521 | 0.623 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.942 | 0.264 | air | asphere |
| 8 | -0.996 | 0.579 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.015 | 0.176 | air | asphere |
| 10 | -15.574 | 0.24 | 1.544 / 55.9 | element 5, asphere |
| 11 | -22.326 | 0.05 | air | asphere |
| 12 | 1.292 | 0.778 | 1.535 / 56.3 | element 6, asphere |
| 13 | 1.274 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.554 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -18.575 | 9.9371E-02 | 1.5215E-02 | -4.8966E-01 | 7.9182E-01 | -6.1282E-01 | 0 | 0 |
| 3 | -5.1303 | -4.4448E-01 | 1.0979E+00 | -2.324E+00 | 2.3304E+00 | -1.1007E+00 | 0 | 0 |
| 4 | -0.45364 | -5.3097E-01 | 8.4647E-01 | -1.6581E+00 | 1.6951E+00 | -1.2147E+00 | 3.4122E-01 | 0 |
| 5 | 0.56417 | -2.8595E-01 | 3.7353E-02 | 1.8581E-01 | -7.5398E-01 | 6.6732E-01 | -2.244E-01 | 0 |
| 6 | 3 | -1.6789E-01 | -8.8489E-02 | 9.9012E-02 | -6.0571E-02 | -2.1203E-01 | 1.7337E-01 | 0 |
| 7 | -1.0473 | -1.5652E-01 | -5.9621E-02 | 1.4702E-01 | -1.2411E-01 | -1.1167E-02 | 4.0901E-02 | 0 |
| 8 | -1.4128 | -9.1222E-02 | 6.9053E-02 | 4.0401E-01 | -8.289E-01 | 6.1161E-01 | -1.5475E-01 | 0 |
| 9 | -2.2081 | -1.6495E-01 | 3.0748E-01 | -2.4096E-01 | 1.0791E-01 | -3.5191E-02 | 8.2714E-03 | 0 |
| 10 | 3.0002 | 2.0776E-01 | -2.4506E-01 | 1.285E-01 | -3.8174E-02 | -5.1522E-03 | 3.968E-03 | 0 |
| 11 | -0.52607 | 2.7687E-01 | -3.6249E-01 | 3.0165E-01 | -1.7269E-01 | 6.0617E-02 | -1.1466E-02 | 8.919E-04 |
| 12 | -3.6812 | -1.1561E-01 | 2.7445E-02 | 1.5008E-02 | -1.0621E-02 | 2.35E-03 | -1.7812E-04 | -1.2558E-06 |
| 13 | -1.4198 | -1.9955E-01 | 1.0624E-01 | -4.3883E-02 | 1.287E-02 | -2.4187E-03 | 2.5402E-04 | -1.1268E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -171.55 | mm | 1.37 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.76 | mm | 0.0701 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.58 | mm | 0.0206 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -95.83 | mm | 0.767 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.2 | mm | 0.0976 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
