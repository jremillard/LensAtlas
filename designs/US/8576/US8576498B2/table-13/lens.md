# Miniature camera lens, 5 elements, 4.41 mm, f/3

- lens: US8576498B2/table-13
- source: US8576498B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.41
- f_number: 3
- half_field_deg: 29.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.41 mm at f/3, with a half field of
29.6 degrees.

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
- Half field: 29.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.474619 | 0.691 | 1.53 / 55.8 | element 1, asphere |
| 2 | -31.833451 | 0.076 | air | asphere |
| 3 | infinity | -0.006 | air | stop |
| 4 | 5.173336 | 0.3 | 1.633 / 23.4 | element 2, asphere |
| 5 | 1.559693 | 0.235 | air | asphere |
| 6 | -25.532765 | 0.638 | 1.583 / 30.2 | element 3, asphere |
| 7 | -2.586935 | 0.288 | air | asphere |
| 8 | -7.024586 | 0.318 | 1.65 / 21.4 | element 4, asphere |
| 9 | -23.959056 | 0.349 | air | asphere |
| 10 | -75.757576 | 1.04 | 1.535 / 56.3 | element 5, asphere |
| 11 | 3.07001 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.381 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.538544 | -1.81825E-02 | 7.92447E-03 | -4.47842E-02 | 5.74699E-02 | -2.70587E-02 | 0 | 0 |
| 2 | 20 | 3.72594E-03 | 7.22325E-02 | 1.57575E-02 | -1.80098E-01 | 1.31935E-01 | 0 | 0 |
| 4 | 0.499528 | -1.23546E-01 | 2.22521E-01 | -2.56299E-01 | 1.01947E-01 | -6.30382E-02 | 0 | 0 |
| 5 | 0.789119 | -1.29272E-01 | 1.57905E-01 | -5.5767E-03 | -1.01245E-01 | 2.36824E-01 | 0 | 0 |
| 6 | -20 | -5.27055E-02 | -1.52118E-01 | 6.02143E-01 | -1.25652E+00 | 1.36627E+00 | 0 | 0 |
| 7 | -2.56133 | -1.25975E-01 | -6.7979E-02 | 2.80233E-02 | 1.24002E-02 | -6.51218E-03 | 0 | 0 |
| 8 | -98.5755 | -7.58045E-02 | -1.00251E-01 | 7.46284E-02 | -1.6271E-02 | -9.70294E-03 | 6.72061E-03 | 0 |
| 9 | 92.9133 | -1.31939E-02 | -4.09038E-02 | 6.7525E-02 | -4.79143E-02 | 1.25041E-02 | -4.50138E-04 | 0 |
| 10 | 100 | -1.72919E-01 | 5.16841E-02 | 8.13055E-03 | -8.47219E-03 | -2.28012E-03 | 5.26238E-04 | 1.59268E-04 |
| 11 | -6.14059 | -9.69126E-02 | 2.94801E-02 | -8.08567E-03 | 8.85424E-04 | 4.72844E-05 | -2.52045E-05 | 1.92721E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.41 | mm | 0.0176 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.65 | mm | 0.0292 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.41 | mm | 0.123 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
