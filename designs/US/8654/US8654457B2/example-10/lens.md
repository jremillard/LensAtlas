# Wide-angle lens, 5 elements, 1.064 mm, f/2.76

- lens: US8654457B2/example-10
- source: US8654457B2
- example: Numerical Example 10, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.064
- f_number: 2.76
- half_field_deg: 93
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Konica Minolta Opto, Inc. from the patent "Wide-angle optical system, and
imaging device". It has 5 elements and 8 aspheric surfaces. The focal length is 1.064 mm at f/2.76,
with a half field of 93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.14 | 0.6 | 1.883 / 40.8 | element 1 |
| 2 | 5.65 | 3.43 | air |  |
| 3 | 7 | 0.99 | 1.531 / 56 | element 2, asphere |
| 4 | 1 | 1.2 | air | asphere |
| 5 | 2.27 | 2.28 | 1.583 / 30.48 | element 3, asphere |
| 6 | -9.57 | 0.63 | air | asphere |
| 7 | infinity | 0.37 | air | stop |
| 8 | 5.04 | 1.68 | 1.531 / 56 | element 4, asphere |
| 9 | -0.92 | 0.1 | air | asphere |
| 10 | -12.75 | 0.6 | 1.583 / 30.48 | element 5, asphere |
| 11 | 2.09 | 0.59 | air | asphere |
| 12 | infinity | 0.5 | 1.564 / 47 |  |
| 13 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -30 | -4.04E-03 | 2.05E-04 | -7.16E-06 | 2.99E-07 |
| 4 | -2.3 | 1.16E-01 | -3.81E-02 | 3.62E-03 | 2.7E-04 |
| 5 | -3.4 | 2.2E-02 | 2.44E-03 | -4.32E-03 | 1.27E-03 |
| 6 | 0 | 1.6E-02 | 1.03E-03 | 1.56E-03 | -1.17E-03 |
| 8 | 0 | -5.8E-02 | 3.49E-02 | -2.69E-02 | 1.92E-02 |
| 9 | -2.4 | -4.7E-02 | -3.35E-02 | 1.38E-02 | 0 |
| 10 | -20 | -9.8E-02 | -7.98E-03 | 5.8E-03 | 0 |
| 11 | -19.1 | -1.04E-01 | 2.28E-02 | -7.74E-04 | -9.56E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.064 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.471 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 2.14 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
