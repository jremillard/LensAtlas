# Wide-angle lens, 3 elements, 2.35 mm, f/2.4

- lens: US7813056B2/table-16
- source: US7813056B2
- example: Table 16, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.35
- f_number: 2.4
- half_field_deg: 63
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and camera system including
the same lens". It has 3 elements and 4 aspheric surfaces. The focal length is 2.35 mm at f/2.4,
with a half field of 63 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.68 | 0.9 | 1.5168 / 64.2 | element 1 |
| 2 | 2.39 | 1.66 | air |  |
| 3 | -4.6 | 4.1 | 1.58362 / 30.2 | element 2, asphere |
| 4 | -2.95 | 0.58 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | -52.9 | 2.25 | 1.50869 / 56 | element 3, asphere |
| 7 | -2.88 | 4.784095 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.58 | 7.01E-03 | -7.26E-03 | -8.72E-03 | 3.59E-03 | 4.77E-04 | -3.33E-04 | 4.67E-07 |
| 4 | -0.726 | 1.42E-02 | 8.94E-03 | -4.18E-03 | 2.93E-03 | -9.12E-04 | 2.78E-04 | -1.14E-05 |
| 6 | -29.3 | 1.95E-02 | -6.16E-03 | 1.91E-03 | 1.3E-03 | 1.9E-03 | 6.6E-05 | -3.98E-04 |
| 7 | -3.49 | -1.01E-02 | 4.95E-03 | -1.01E-02 | 3.41E-03 | -2.56E-04 | 9.33E-06 | -7.46E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 8.2E-06 | -1.67E-07 | 4.05E-07 | 1.87E-07 | 8.51E-08 | 3.89E-08 | -9.86E-09 |
| 4 | -8.4E-06 | -2.67E-06 | 2.78E-07 | 1.07E-06 | 9.45E-07 | 5.94E-07 | 2.53E-07 |
| 6 | -5.58E-04 | -2.34E-05 | -1.8E-05 | -1.32E-05 | -8.4E-06 | -3.79E-06 | 2.13E-07 |
| 7 | 7.52E-07 | -1.31E-06 | -6.06E-07 | -2.51E-07 | -8.62E-08 | -1.8E-08 | 6.65E-09 |

| surface | A17 | A18 |
|---|---|---|
| 3 | -8.08E-09 | -4.38E-10 |
| 4 | 1.21E-08 | -1.13E-07 |
| 6 | 2.66E-06 | 3.36E-06 |
| 7 | 1.25E-08 | 1.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.35 | mm | 0.026 | printed | lens table of Table 16 in text.md |
| f_element1 | focal length of element 1 in air |  | -5.51 | mm | 0.0441 | printed | lens table of Table 16 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.73 | mm | 0.0189 | printed | lens table of Table 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.7841). The
  image distance follows from radii that are printed with two decimals only, and comes out 1 %
  longer than printed.
- Focal length: the table gives 2.365 mm and the patent prints 2.35. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
