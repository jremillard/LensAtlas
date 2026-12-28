# Miniature camera lens, 3 elements, 2.755 mm, f/2.85

- lens: US8018662B2/example-4
- source: US8018662B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.755
- f_number: 2.85
- half_field_deg: 32.42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 3 elements and
6 aspheric surfaces. The focal length is 2.755 mm at f/2.85, with a half field of 32.42 degrees.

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
| 2 | 1.136 | 0.435 | 1.5247 / 56.2 | 1 in the patent, element 1, asphere |
| 3 | 17.127 | 0.4259 | air | 2 in the patent, asphere |
| 4 | -1.336 | 0.28 | 1.6142 / 26 | 3 in the patent, element 2, asphere |
| 5 | 113.986 | 0.3072 | air | 4 in the patent, asphere |
| 6 | 0.759 | 0.592 | 1.5247 / 56.2 | 5 in the patent, element 3, asphere |
| 7 | 1.156 | 0.5 | air | 6 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5168 / 64.2 | 7 in the patent |
| 9 | infinity | 0.438 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.01354803 | -1.351444E-01 | 4.561194E-01 | -4.9507E+00 | 1.380837E+01 | -1.997703E+01 | 0 | 0 |
| 3 | 0 | -5.176951E-01 | 2.474208E+00 | -2.162632E+01 | 8.261589E+01 | -1.669586E+02 | 1.320005E+02 | 0 |
| 4 | 0 | -1.889776E+00 | 1.03262E+01 | -5.118409E+01 | 1.742297E+02 | -3.063878E+02 | 2.151946E+02 | 0 |
| 5 | 0 | -2.635824E+00 | 1.21652E+01 | -3.995768E+01 | 8.902605E+01 | -1.044775E+02 | 5.015896E+01 | 0 |
| 6 | -4.85325 | -5.426235E-01 | 4.459239E-01 | -2.630135E-01 | 9.668535E-02 | -4.078648E-02 | 3.120054E-02 | -8.779699E-03 |
| 7 | -2.59426 | -4.321099E-01 | 2.627892E-01 | -6.13259E-02 | -7.668307E-02 | 6.751941E-02 | -2.067252E-02 | 1.762155E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.755 | mm | 0.011 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
