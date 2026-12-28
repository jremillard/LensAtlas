# Miniature camera lens, 4 elements, 2.86 mm, f/2.07

- lens: US9223062B2/example-7
- source: US9223062B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.07
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.86 mm at f/2.07, with a half field of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.131 | air | stop in the patent, stop |
| 2 | 1.597 | 0.71 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -5.46 | 0.117 | air | 2 in the patent, asphere |
| 4 | -2.317 | 0.269 | 1.6349 / 23.97 | 3 in the patent, element 2, asphere |
| 5 | -9.455 | 0.518 | air | 4 in the patent, asphere |
| 6 | -1.603 | 0.438 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.726 | 0.142 | air | 6 in the patent, asphere |
| 8 | 2.955 | 0.487 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.782 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.17 | 9 in the patent |
| 11 | infinity | 0.516 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2488 | -5.414E-02 | 3.12E-01 | -1.361E+00 | 2.458E+00 | -1.8E+00 | -4.257E-01 | 0 |
| 3 | 0 | -8.851E-02 | -5.988E-01 | 5.808E-01 | -5.448E-01 | 6.002E-01 | -4.325E-01 | 0 |
| 4 | 0 | 2.045E-02 | -7.666E-01 | 1.185E-01 | 1.614E+00 | -1.839E+00 | 7.157E-01 | 0 |
| 5 | 48.35 | 1.762E-01 | -5.149E-01 | 5.674E-01 | -4.777E-01 | 2.216E-01 | -8.974E-02 | 0 |
| 6 | 0 | 1.254E-01 | -1.776E-03 | -4.772E-01 | 2.991E-01 | 4.785E-01 | -7.615E-01 | 0 |
| 7 | -0.5893 | 5.572E-01 | -6.129E-01 | 7.701E-01 | -3.874E-01 | -5.62E-02 | 1.63E-01 | 0 |
| 8 | 0 | -2.179E-01 | 9.278E-02 | -1.034E-02 | -2.491E-03 | 2.77E-04 | 1.35E-04 | -2.04E-05 |
| 9 | -5.258 | -1.142E-01 | 5.84E-02 | -2.223E-02 | 4.483E-03 | -1.957E-04 | -7.575E-05 | 8.708E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
