# Miniature camera lens, 6 elements, 3.78 mm, f/2.35

- lens: US9268116B2/embodiment-2
- source: US9268116B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.78
- f_number: 2.35
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.78 mm at f/2.35, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.648 | 0.492 | 1.544 / 55.9 | element 1, asphere |
| 2 | 30.816 | 0.013 | air | asphere |
| 3 | infinity | 0.107 | air | stop |
| 4 | -3.759 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | -31.669 | 0.133 | air | asphere |
| 6 | 2.354 | 0.235 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.059 | 0.232 | air | asphere |
| 8 | 46.55 | 0.465 | 1.544 / 55.9 | element 4, asphere |
| 9 | -3.988 | 0.33 | air | asphere |
| 10 | -1.896 | 0.406 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.992 | 0.183 | air | asphere |
| 12 | -8.393 | 0.801 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.377 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.415 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.372 | 1.2162E-01 | -1.0729E-01 | 3.1552E-01 | -7.2424E-01 | 8.0549E-01 | -3.7914E-01 |
| 2 | -1 | -1.4605E-02 | -4.9334E-02 | 1.3215E-01 | -5.3851E-01 | 8.4634E-01 | -5.076E-01 |
| 4 | -0.87825 | 1.3567E-01 | -1.0978E-01 | 4.409E-02 | -3.4681E-01 | 1.1126E+00 | -8.8583E-01 |
| 5 | -30 | 6.8476E-02 | -4.4189E-02 | -4.1135E-02 | 9.8854E-02 | 2.0394E-01 | -2.1609E-01 |
| 6 | 2.999 | -3.3002E-01 | 8.1739E-02 | -3.3974E-01 | 3.9517E-01 | -9.3273E-02 | 0 |
| 7 | 1.9319 | -2.265E-01 | -2.9738E-02 | 1.4694E-02 | 1.7162E-02 | -2.2954E-02 | 3.2777E-03 |
| 8 | -30 | -2.5197E-02 | -2.1466E-02 | 9.2536E-03 | -1.946E-03 | 2.5795E-03 | -4.5674E-03 |
| 9 | -30 | -6.9768E-02 | -4.9231E-02 | -1.3937E-03 | 7.7438E-03 | 5.7532E-03 | 3.947E-03 |
| 10 | -2.0445 | 1.3297E-01 | -3.5573E-04 | -1.4231E-01 | 1.3166E-01 | -6.2943E-02 | 1.3113E-02 |
| 11 | -3.6949 | -3.6615E-02 | 1.7025E-01 | -1.1156E-01 | 3.1627E-02 | -4.6469E-03 | 4.6426E-04 |
| 12 | -1 | -5.9571E-02 | -2.4867E-02 | 2.7059E-02 | -7.4817E-03 | 8.284E-04 | 8.0095E-07 |
| 13 | -8.5441 | -5.8798E-02 | 2.0639E-02 | -6.7998E-03 | 1.4333E-03 | -1.8522E-04 | 1.0634E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.78 | mm | 0.0151 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -37.19 | mm | 0.298 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.77 | mm | 0.0542 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
