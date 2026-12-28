# Camera lens, 5 elements, 6.5 mm, f/3.1

- lens: US8665533B2/embodiment-1
- source: US8665533B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.5
- f_number: 3.1
- half_field_deg: 31.85
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and optical imaging device
including the same". It has 5 elements and 5 aspheric surfaces. The focal length is 6.5 mm at f/3.1,
with a half field of 31.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.437 | 0.5 | 1.517 / 52.1 | element 1 |
| 2 | 4.789 | 1.088 | air |  |
| 3 | 5.743 | 1.426 | 1.821 / 24.1 | element 2, asphere |
| 4 | 7.271 | 10.541 | air | asphere |
| 5 | infinity | 0 | air | stop in the patent, stop |
| 6 | 3.898 | 1.396 | 1.768 / 49.2 | element 3, asphere |
| 7 | -18.813 | 0.11 | air |  |
| 8 | 8.631 | 0.762 | 1.821 / 24.1 | element 4, asphere |
| 9 | 2.83 | 4.664 | air | asphere |
| 10 | 200 | 1.408 | 1.883 / 40.8 | element 5 |
| 11 | -14.939 | 2.985 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.690644 | -2.061899E-05 | -6.329558E-06 | -1.533885E-06 | 7.263593E-08 |
| 4 | -9.233583 | 2.151908E-03 | -1.988188E-04 | 7.151402E-06 | -1.177426E-07 |
| 6 | -1.040585 | 8.50799E-04 | -1.052304E-06 | -1.893851E-05 | 0 |
| 8 | 0.711831 | -3.961101E-03 | 5.045714E-04 | 0 | 0 |
| 9 | -1 | 1.642222E-03 | 1.147907E-03 | -4.533634E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
