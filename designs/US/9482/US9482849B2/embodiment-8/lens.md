# Miniature camera lens, 5 elements, 2.37 mm, f/1.95

- lens: US9482849B2/embodiment-8
- source: US9482849B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.37
- f_number: 1.95
- half_field_deg: 43.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.37 mm at f/1.95, with a half field of 43.1 degrees.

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
- Half field: 43.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.103 | air | stop |
| 2 | 1.423 | 0.33 | 1.565 / 56 | element 1, asphere |
| 3 | 2.559 | 0.168 | air | asphere |
| 4 | 5.652 | 0.278 | 1.565 / 56 | element 2, asphere |
| 5 | 10.523 | 0.05 | air | asphere |
| 6 | 1.936 | 0.279 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.599 | 0.307 | air | asphere |
| 8 | -1.487 | 0.592 | 1.565 / 56 | element 4, asphere |
| 9 | -0.616 | 0.03 | air | asphere |
| 10 | -163.399 | 0.748 | 1.65 / 21.4 | element 5, asphere |
| 11 | 0.903 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.188 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.9011 | -3.6637E-02 | 2.1301E+00 | -1.7093E+01 | 6.3176E+01 | -1.1853E+02 | 8.5534E+01 | 0 |
| 3 | -2.9269 | -2.0013E-01 | 2.9652E-01 | -5.6354E+00 | 1.7234E+01 | -3.2498E+01 | 2.8334E+01 | 0 |
| 4 | -19.87 | -1.3726E-01 | -1.1549E+00 | 2.991E+00 | -1.8676E+01 | 4.8561E+01 | -3.4926E+01 | 0 |
| 5 | -15.305 | -8.8078E-01 | -2.1787E+00 | 2.7158E+01 | -1.393E+02 | 3.8856E+02 | -5.3039E+02 | 2.7821E+02 |
| 6 | -15.93 | -8.7061E-01 | 6.5169E-01 | -3.4503E+00 | 1.4411E+01 | -1.5646E+01 | 8.3941E-01 | -9.7457E-02 |
| 7 | -3.4028 | -1.59705E-01 | -4.2234E-01 | 1.8005E+00 | -3.4284E+00 | 4.6604E+00 | -3.8601E+00 | 1.224E+00 |
| 8 | -0.68262 | -2.9907E-02 | -5.0342E-01 | 2.5776E+00 | -3.2288E+00 | 1.4334E+00 | 3.3824E-01 | -4.5562E-01 |
| 9 | -1.5409 | 2.628E-01 | -1.3271E+00 | 2.9658E+00 | -4.197E+00 | 4.3562E+00 | -2.5739E+00 | 6.0211E-01 |
| 10 | -30 | -7.4508E-02 | 8.7891E-02 | -8.392E-02 | 3.769E-02 | -8.5672E-03 | 2.1586E-03 | -9.3032E-04 |
| 11 | -8.8324 | -7.6782E-02 | 4.3868E-02 | -1.9699E-02 | 4.3836E-03 | -2.5394E-04 | -7.3896E-05 | 1.0254E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.37 | mm | 0.00948 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.14 | mm | 0.0411 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.17 | mm | 0.169 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.65 | mm | 0.0852 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.38 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
