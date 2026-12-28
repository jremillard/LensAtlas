# Wide-angle lens, 6 elements, 2.89 mm, f/2.25

- lens: US10036873B2/embodiment-7
- source: US10036873B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.25
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.89 mm at f/2.25, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.011 | 0.535 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.536 | 0.05 | air | asphere |
| 3 | 1.422 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 4 | 0.939 | 0.181 | air | asphere |
| 5 | infinity | 0.096 | air | stop |
| 6 | 8.983 | 0.526 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.35 | 0.03 | air | asphere |
| 8 | 8.466 | 0.27 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.528 | 0.166 | air | asphere |
| 10 | infinity | 0.396 | air |  |
| 11 | -1.877 | 0.698 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.654 | 0.04 | air | asphere |
| 13 | -98.696 | 0.404 | 1.535 / 55.8 | element 6, asphere |
| 14 | 0.764 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -63.058 | 2.4474E-02 | -1.9979E-02 | 1.3937E-02 | -4.724E-03 | 6.319E-04 | 0 | 0 |
| 2 | -51.332 | 9.2434E-03 | 5.981E-04 | 3.0246E-03 | -3.1582E-03 | 8.1847E-04 | 0 | 0 |
| 3 | -3.8817 | 8.9277E-02 | -3.5708E-01 | 4.2072E-01 | -3.8915E-01 | 6.1788E-02 | 0 | 0 |
| 4 | -3.9585 | 5.3496E-02 | 1.6759E-01 | -8.7486E-01 | 1.2297E+00 | 0 | 0 | 0 |
| 6 | 40.546 | -5.0979E-02 | -7.4311E-02 | 2.3292E-01 | -4.414E-01 | 2.8832E-02 | 6.4804E-01 | 0 |
| 7 | -1.3244 | -8.7629E-02 | 9.7734E-02 | -4.9372E-01 | 4.5088E-01 | -2.4922E-02 | -3.2202E-01 | 0 |
| 8 | -9.9323 | -1.7236E-01 | 4.8997E-01 | -1.1298E+00 | 1.4829E+00 | -9.7207E-01 | 2.2093E-01 | 0 |
| 9 | -50 | 1.5119E-01 | -5.2994E-01 | 1.349E+00 | -2.2878E+00 | 2.3521E+00 | -1.301E+00 | 2.9556E-01 |
| 11 | -1.8679 | -2.7206E-01 | 9.1578E-01 | -2.783E+00 | 4.9859E+00 | -4.9777E+00 | 2.6257E+00 | -5.6711E-01 |
| 12 | -4.1819 | -5.2959E-01 | 1.049E+00 | -1.5237E+00 | 1.321E+00 | -5.9978E-01 | 1.3153E-01 | -1.0753E-02 |
| 13 | 63.498 | -1.7707E-01 | 1.0879E-01 | -4.6882E-02 | 1.7023E-02 | -4.1071E-03 | 5.3789E-04 | -2.8872E-05 |
| 14 | -5.9454 | -1.4606E-01 | 9.636E-02 | -4.6474E-02 | 1.4098E-02 | -2.7063E-03 | 2.9816E-04 | -1.4019E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.74 | mm | 0.0459 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.54 | mm | 0.0123 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.42 | mm | 0.0114 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
