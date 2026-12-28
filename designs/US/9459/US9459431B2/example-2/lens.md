# Wide-angle lens, 3 elements, 2.086 mm, f/4

- lens: US9459431B2/example-2
- source: US9459431B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.086
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 3 elements and 6 aspheric surfaces. The focal length is 2.086 mm at
f/4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.
- The image surface is a sphere with a radius of -8.3306, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1841 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.3 | 0.8543 | air | asphere |
| 3 | 3.1221 | 0.8 | 1.53048 / 55.7 | element 2, asphere |
| 4 | infinity | 1.894 | 1.53048 / 55.7 | stop |
| 5 | -0.3577 | 0.2 | air | asphere |
| 6 | -0.4501 | 0.8 | 1.632 / 23.4 | element 3, asphere |
| 7 | 5.4937 | 1.5 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -2.37474 | -5.77E-03 | -1.23E-03 | 3.01E-04 | -1.23E-05 | -2.12E-07 |
| 2 | -0.64061 | -7.287E-02 | -5.18E-02 | 4.3297E-02 | -8.81E-03 | 7.86E-04 |
| 3 | 4.235883 | -1.1207E-01 | 5.5411E-02 | 2.4393E-02 | -3.602E-02 | -2.99E-02 |
| 5 | -3.07936 | -2.4704E-01 | -5.95E-03 | 3.50232E-01 | -3.1983E-01 | 9.05E-02 |
| 6 | -10.1558 | 2.08573E-01 | -2.1939E-01 | 1.25986E-01 | -3.776E-02 | 4.38E-03 |
| 7 | 2.661032 | 2.7001E-02 | -2.896E-02 | 9.531E-03 | -1.55E-03 | 8.07E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.086 | mm | 0.00834 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 85.0 deg | 2.502 | mm | 0.05 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, which
  surfaces belong to an element, curved image surface.
- **Doubtful value** `ih` (no ray gets through): printed Y′ is 2.502, but the chief ray at the 85
  degree half field cannot be traced through the printed surfaces.
