# Miniature camera lens, 3 elements, 2.755 mm, f/2.86

- lens: US8018662B2/example-2
- source: US8018662B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.755
- f_number: 2.86
- half_field_deg: 32.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.755 mm at f/2.86, with a half field of 32.42 degrees.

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
- Half field: 32.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.01 | air | stop in the patent, stop |
| 2 | 1.125 | 0.435 | 1.5247 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 12.5 | 0.4343 | air | 2 in the patent, asphere |
| 4 | -1.318 | 0.28 | 1.6142 / 26 | 3 in the patent, element 2, asphere |
| 5 | 200 | 0.3127 | air | 4 in the patent, asphere |
| 6 | 0.746 | 0.592 | 1.5247 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.151 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | 7 in the patent |
| 9 | infinity | 0.4379 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0891465 | -1.158943E-01 | 5.412113E-01 | -5.39887E+00 | 1.603254E+01 | -2.345668E+01 | 0 | 0 |
| 3 | 0 | -4.790185E-01 | 2.426647E+00 | -2.200582E+01 | 8.918107E+01 | -1.958162E+02 | 1.699995E+02 | 0 |
| 4 | 0 | -1.823482E+00 | 9.504319E+00 | -4.451214E+01 | 1.418019E+02 | -2.40322E+02 | 1.681818E+02 | 0 |
| 5 | 0 | -2.594266E+00 | 1.190408E+01 | -3.898828E+01 | 8.625526E+01 | -1.020029E+02 | 5.016222E+01 | 0 |
| 6 | -4.684036 | -5.101275E-01 | 4.956688E-01 | -4.215493E-01 | 2.386715E-01 | -5.101631E-02 | -4.402596E-02 | 2.777939E-02 |
| 7 | -3.506741 | -3.564409E-01 | 2.168872E-01 | -6.727847E-02 | -5.373438E-02 | 6.234373E-02 | -2.59722E-02 | 3.851417E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.755 | mm | 0.011 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
