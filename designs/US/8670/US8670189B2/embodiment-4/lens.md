# Miniature camera lens, 4 elements, 2.83 mm, f/2.6

- lens: US8670189B2/embodiment-4
- source: US8670189B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.6
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.83 mm at f/2.6, with a
half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.009 | air | stop |
| 2 | 1.62388 | 0.494 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.2969 | 0.446 | air | asphere |
| 4 | -1.1527 | 0.329 | 1.65 / 21.4 | element 2, asphere |
| 5 | -4.3207 | 0.179 | air | asphere |
| 6 | 2.01029 | 0.57 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.11336 | 0.158 | air | asphere |
| 8 | 1.38999 | 0.28 | 1.535 / 56.3 | element 4, asphere |
| 9 | 0.72213 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.396 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.10493 | -5.08997E-02 | -2.83875E-02 | -1.51367E+00 | 4.64656E+00 | -7.50289E+00 | 0 | 0 |
| 3 | -1 | -2.80419E-01 | -8.61338E-02 | -1.03989E+00 | 3.02268E+00 | -3.54204E+00 | 0 | 0 |
| 4 | -0.0343001 | -4.20448E-01 | 3.6142E-01 | 1.7712E+00 | 5.08594E-01 | -3.94783E+00 | -1.71109E+00 | 4.79244E+00 |
| 5 | 12.6006 | -6.49257E-01 | 9.07464E-01 | -3.5445E-02 | 1.56724E-01 | 8.48545E-02 | -2.55333E-01 | -1.13989E-01 |
| 6 | -11.3082 | -1.22332E-01 | 9.82104E-02 | -5.31857E-02 | -1.7467E-02 | 1.07819E-02 | 1.0289E-02 | -4.60023E-03 |
| 7 | -20 | 2.89089E-01 | -2.38975E-01 | 5.48657E-02 | 4.55855E-03 | -3.13369E-03 | -1.3082E-03 | 5.38201E-04 |
| 8 | -6.79866 | -2.43741E-01 | 1.42295E-01 | -2.3809E-02 | -1.61454E-02 | -8.91463E-04 | 8.80385E-04 | 4.43877E-04 |
| 9 | -3.88762 | -2.24582E-01 | 1.28049E-01 | -4.93485E-02 | 5.3087E-03 | 1.4391E-03 | -9.34772E-04 | 1.78029E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.52 | mm | 0.0202 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
