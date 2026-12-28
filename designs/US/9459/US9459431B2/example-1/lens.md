# Wide-angle lens, 3 elements, 1.986 mm, f/4

- lens: US9459431B2/example-1
- source: US9459431B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.986
- f_number: 4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KONICA MINOLTA, INC. from the patent "Wide angle lens, imaging optical device
and digital equipment". It has 3 elements and 6 aspheric surfaces. The focal length is 1.986 mm at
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
- The image surface is a sphere with a radius of -7.4069, not a plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8058 | 0.8 | 1.53048 / 55.7 | element 1, asphere |
| 2 | 1.3 | 1.0015 | air | asphere |
| 3 | 2.3852 | 0.8 | 1.53048 / 55.7 | element 2, asphere |
| 4 | infinity | 1.0918 | 1.53048 / 55.7 | stop |
| 5 | -0.8636 | 0.2 | air | asphere |
| 6 | -12.9751 | 0.8 | 1.632 / 23.4 | element 3, asphere |
| 7 | 2.4223 | 1.453 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.25796 | -5.76E-03 | -1.2E-03 | 2.64E-04 | -1.37E-05 | 8.96E-08 |
| 2 | -0.47418 | 5.0212E-02 | -1.2986E-01 | 6.7469E-02 | -1.591E-02 | 1.69E-03 |
| 3 | -0.24297 | -1.6797E-01 | 8.9188E-02 | -9.329E-02 | 2.945E-03 | 3.24E-12 |
| 5 | -3.30019 | -2.5941E-01 | -9.566E-02 | 6.61748E-01 | -4.1825E-01 | 1.87E-11 |
| 6 | -30 | 2.4971E-02 | -1.3365E-01 | 1.32045E-01 | -4.418E-02 | 2.02E-03 |
| 7 | -17.605 | 6.82E-04 | -1.99E-02 | 8.264E-03 | -1.45E-03 | 5.59E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.986 | mm | 0.00794 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.453 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 85.0 deg | 2.455 | mm | 0.0491 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, which
  surfaces belong to an element, curved image surface.
