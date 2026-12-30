# Camera lens, 4 elements, 2.62 mm

- lens: US10330888B2/example-3
- source: US10330888B2
- example: Example 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.62
- f_number: 2.8
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by SONY CORPORATION from the patent "Imaging device and electronic apparatus". It has
4 elements and 2 aspheric surfaces. The focal length is 2.62 mm at f/2.8, with a half field of 38.2
degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.524 | 1.043 | 1.51 / 57.3 | element 1, asphere |
| 2 | -1.349 | 0.06 | 1.59 / 29.6 | element 2 |
| 3 | -4.833 | 0.06 | 1.51 / 57.3 | element 3 |
| 4 | infinity | 0.832 | 1.52 / 55 |  |
| 5 | infinity | 0.14 | 1.51 / 57.3 | element 4 |
| 6 | -3.558 | 1.466 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.689 | -3.22E-02 | -3.36E-02 | 2.09E-02 | -2.3E-02 |
| 6 | -0.811 | 7.97E-02 | -9.43E-03 | -4.41E-03 | 1.22E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.62 | mm | 0.0105 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image surface is a sphere with a radius of -3.343, not a plane.
- Stop: the patent says that the glass substrate carries the diaphragm. Its front surface is taken;
  there the image on the curved surface is sharp over the whole field, at the back of the glass it
  is not. No expected value depends on it.
