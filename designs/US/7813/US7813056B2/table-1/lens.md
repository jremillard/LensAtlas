# Wide-angle lens, 3 elements, 2.22 mm, f/2.4

- lens: US7813056B2/table-1
- source: US7813056B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- f_number: 2.4
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujinon Corporation from the patent "Imaging lens and camera system including
the same lens". It has 3 elements and 4 aspheric surfaces. The focal length is 2.22 mm at f/2.4,
with a half field of 64 degrees.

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
- Half field: 64.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.75 | 1.05 | 1.5168 / 64.2 | element 1 |
| 2 | 2.26 | 3.04 | air |  |
| 3 | -4.88 | 2 | 1.58362 / 30.2 | element 2, asphere |
| 4 | -2.58 | 0.65 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | -134.88 | 1.85 | 1.50869 / 56 | element 3, asphere |
| 7 | -2.67 | 4.389404 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -3.57 | -3.09E-03 | -7.54E-03 | -8.63E-03 | 3.61E-03 | 4.8E-04 | -3.33E-04 | 4.87E-07 |
| 4 | -0.621 | 1.03E-02 | 7.17E-03 | -4.38E-03 | 2.92E-03 | -9.12E-04 | 2.78E-04 | -1.14E-05 |
| 6 | -29.3 | 1.7E-02 | -6.8E-03 | 1.86E-03 | 1.3E-03 | 1.9E-03 | 6.6E-05 | -3.98E-04 |
| 7 | -3.47 | -1.22E-02 | 4.73E-03 | -1E-02 | 3.43E-03 | -2.54E-04 | 9.56E-06 | -7.44E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 8.2E-06 | -1.67E-07 | 4.05E-07 | 1.87E-07 | 8.51E-08 | 3.89E-08 | -9.86E-09 |
| 4 | -8.4E-06 | -2.67E-06 | 2.78E-07 | 1.07E-06 | 9.45E-07 | 5.94E-07 | 2.53E-07 |
| 6 | -5.58E-04 | -2.34E-05 | -1.8E-05 | -1.32E-05 | -8.4E-06 | -3.79E-06 | 2.13E-07 |
| 7 | 7.54E-07 | -1.31E-06 | -6.06E-07 | -2.51E-07 | -8.62E-08 | -1.8E-08 | 6.65E-09 |

| surface | A17 | A18 |
|---|---|---|
| 3 | -8.08E-09 | -4.38E-10 |
| 4 | 1.21E-08 | -1.13E-07 |
| 6 | 2.66E-06 | 3.36E-06 |
| 7 | 1.25E-08 | 1.17E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.03 | printed | table 3 in text.md |
| f_element1 | focal length of element 1 in air |  | -4.92 | mm | 0.0394 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 4.34 | mm | 0.0174 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 4.3894). The
  table gives a focal length of 2.245 mm and an image distance 0.05 mm longer than printed; the
  printed focal length (2.22) is 1 % shorter too. The radii are printed with two decimals only,
  which explains both.
