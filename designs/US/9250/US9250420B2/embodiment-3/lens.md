# Miniature camera lens, 5 elements, 2.6 mm, f/1.85

- lens: US9250420B2/embodiment-3
- source: US9250420B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.6
- f_number: 1.85
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.6 mm at f/1.85, with a half field of 40.8 degrees.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.125 | air | stop |
| 2 | 1.409 | 0.307 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.547 | 0.099 | air | asphere |
| 4 | infinity | 0.053 | air |  |
| 5 | 2.303 | 0.391 | 1.544 / 55.9 | element 2, asphere |
| 6 | -3.121 | 0.03 | air | asphere |
| 7 | 71.564 | 0.24 | 1.64 / 23.3 | element 3, asphere |
| 8 | 3.481 | 0.448 | air | asphere |
| 9 | -0.917 | 0.415 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.647 | 0.03 | air | asphere |
| 11 | 1.595 | 0.486 | 1.64 / 23.3 | element 5, asphere |
| 12 | 0.804 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.1235 | -8.5771E-02 | 4.6767E-01 | -3.335E+00 | 9.9198E+00 | -1.5158E+01 | 8.5607E+00 | 0 |
| 3 | -2.4207 | -1.0086E-01 | -4.5682E-01 | -3.5654E-01 | 9.2631E-01 | -3.6486E+00 | 4.8887E+00 | 0 |
| 5 | -20.204 | 4.2237E-02 | -1.4964E+00 | 5.1314E+00 | -2.273E+01 | 4.2844E+01 | -2.5844E+01 | 0 |
| 6 | -1.9753 | -6.6407E-01 | 2.477E+00 | -1.0492E+01 | 2.3821E+01 | -2.4151E+01 | 8.6529E+00 | 0 |
| 7 | -90 | -5.5061E-01 | 2.9964E+00 | -1.415E+01 | 4.4012E+01 | -7.4358E+01 | 6.302E+01 | -2.1663E+01 |
| 8 | -3.9513 | -1.1532E-02 | 2.9057E-01 | -1.2352E+00 | 3.0958E+00 | -4.1322E+00 | 2.599E+00 | -6.0508E-01 |
| 9 | -3.0436 | -1.7215E-01 | 5.6625E-01 | -1.2797E+00 | 3.3975E+00 | -4.2753E+00 | 2.4476E+00 | -5.4647E-01 |
| 10 | -3.2603 | -5.049E-01 | 1.2531E+00 | -2.5976E+00 | 4.086E+00 | -3.3123E+00 | 1.264E+00 | -1.8277E-01 |
| 11 | -2.7409 | -1.41E-01 | 7.5197E-02 | -1.9428E-02 | -2.0613E-03 | 2.9445E-03 | -7.2627E-04 | 5.4895E-05 |
| 12 | -6.2379 | -3.5376E-02 | -7.1139E-03 | 1.5246E-02 | -8.7384E-03 | 2.4555E-03 | -3.3709E-04 | 1.6854E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.26 | mm | 0.13 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.73 | mm | 0.0458 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
