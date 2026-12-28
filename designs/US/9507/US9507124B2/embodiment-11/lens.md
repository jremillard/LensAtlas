# Wide-angle lens, 4 elements, 1.29 mm, f/2.5

- lens: US9507124B2/embodiment-11
- source: US9507124B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 2.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.29 mm at f/2.5, with a half field of 45 degrees.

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
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.489 | 0.23 | 1.667 / 33 | element 1, asphere |
| 2 | 0.841 | 0.981 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -14.867 | 0.571 | 1.535 / 55.7 | element 2, asphere |
| 5 | -1.774 | 0.208 | air | asphere |
| 6 | 2.467 | 0.643 | 1.535 / 55.7 | element 3, asphere |
| 7 | -0.647 | 0.07 | air | asphere |
| 8 | -5.573 | 0.257 | 1.639 / 23.5 | element 4, asphere |
| 9 | 1.269 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.494 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.037986 | 9.4314E-01 | -1.3994E+00 | 3.455E+00 | -3.8413E+00 | 1.488E+00 | 0 | 0 |
| 2 | -1.5987 | 1.6429E+00 | -1.9602E-01 | 4.4986E+00 | -7.6489E+00 | -2.3286E+00 | 0 | 0 |
| 4 | 90 | -7.299E-01 | -3.818E+00 | 2.9683E+01 | -2.9404E+02 | 6.2334E+02 | -7.0874E+02 | 0 |
| 5 | 7.0162 | -7.2315E-01 | -1.7864E+00 | 6.2935E+00 | -1.0942E+01 | 3.9044E+00 | -1.7012E+00 | 0 |
| 6 | -25.982 | -9.3657E-02 | -1.2417E+00 | 2.7546E-02 | 2.0019E+00 | -9.1187E-01 | 2.5721E-01 | 0 |
| 7 | -6.4484 | -1.5255E-01 | -1.9975E+00 | 5.2011E+00 | -6.2973E+00 | 2.9616E+00 | -1.1138E-01 | 0 |
| 8 | 39.438 | 1.1767E+00 | -9.657E+00 | 2.4038E+01 | -2.7661E+01 | 1.1376E+01 | 4.5134E+00 | -4.0926E+00 |
| 9 | -10.782 | 4.7639E-01 | -3.8157E+00 | 9.7803E+00 | -1.3697E+01 | 1.1082E+01 | -4.8026E+00 | 8.5274E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.03 | mm | 0.00824 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
