# Wide-angle lens, 4 elements, 1.39 mm, f/2.65

- lens: US9507124B2/embodiment-8
- source: US9507124B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- f_number: 2.65
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, imaging unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.39 mm at f/2.65, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.762 | 0.3 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.717 | 0.845 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | 4.709 | 0.733 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.932 | 0.07 | air | asphere |
| 6 | 7.412 | 0.656 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.5 | 0.04 | air | asphere |
| 8 | -0.563 | 0.25 | 1.634 / 23.8 | element 4, asphere |
| 9 | 100 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.696 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.28491 | 8.9482E-01 | -1.7298E+00 | 3.4292E+00 | -3.8627E+00 | 1.488E+00 | 0 | 0 |
| 2 | -2.6796 | 2.7286E+00 | -2.0392E+00 | 4.4126E+00 | 2.9041E+01 | -6.6571E+01 | 0 | 0 |
| 4 | -73.234 | 9.0878E-02 | -1.8727E+00 | 2.4158E+01 | -1.8691E+02 | 6.2334E+02 | -7.0874E+02 | 0 |
| 5 | -0.34659 | 3.8477E-01 | -1.2862E+00 | 1.9962E+00 | -3.4605E+00 | 3.9044E+00 | -1.7012E+00 | 0 |
| 6 | -3.3332 | 2.1416E-01 | -3.5268E-01 | -1.1955E+00 | 2.1516E+00 | -9.1187E-01 | 2.5721E-01 | 0 |
| 7 | -3.0131 | 3.1968E-01 | -2.3389E+00 | 5.2797E+00 | -5.6892E+00 | 2.9616E+00 | -1.1138E-01 | 0 |
| 8 | -2.8568 | 1.5916E+00 | -9.4809E+00 | 2.3718E+01 | -2.7486E+01 | 1.1376E+01 | 4.5134E+00 | -4.0926E+00 |
| 9 | -2.5236 | 9.4693E-01 | -4.2405E+00 | 1.0021E+01 | -1.3775E+01 | 1.1082E+01 | -4.8026E+00 | 8.5274E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.89 | mm | 0.00712 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.88 | mm | 0.00704 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
