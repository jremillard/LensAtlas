# Wide-angle lens, 4 elements, 1.03 mm

- lens: US8184384B2/example-6
- source: US8184384B2
- example: Example 6, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.03
- f_number: not given
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 5 aspheric surfaces. The focal length is 1.03 mm, with a half field of 65
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 2 | 1.58 / 30.2 | element 1 |
| 2 | 20 | 0.76 | air |  |
| 3 | 200 | 1.2 | 1.53 / 55.2 | element 2 |
| 4 | 0.78 | 1.61 | air | asphere |
| 5 | 1.69 | 2.12 | 1.63 / 23.6 | element 3, asphere |
| 6 | 7.58 | 0.16 | air | asphere |
| 7 | infinity | 0.23 | air | stop |
| 8 | 4.29 | 2 | 1.53 / 55.2 | element 4, asphere |
| 9 | -1.22 | 1 | air | asphere |
| 10 | infinity | 0.5 | 1.52 / 64.2 |  |
| 11 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.9823 | -2.97E-02 | -2.53E-02 | 1.11E-02 | 6.84E-03 | 4.21E-03 | 6.15E-04 | -5.61E-04 |
| 5 | 0 | -4.77E-02 | 4.85E-02 | -6.7E-03 | 7.86E-03 | -3.17E-03 | -1.61E-03 | -3.01E-04 |
| 6 | 0 | -1.02E-01 | 1.76E-01 | 1.49E-01 | -1.33E-01 | -4.02E-01 | -5.34E-01 | -9.01E-02 |
| 8 | 0 | -6.83E-02 | 1.65E-02 | 2.62E-02 | 2.56E-02 | -2.68E-03 | -3.16E-02 | -2.96E-02 |
| 9 | 0 | -4.37E-02 | 9.31E-02 | -2.6E-02 | -2.54E-02 | 9.73E-03 | 6.93E-03 | 1.75E-03 |

| surface | A10 |
|---|---|
| 4 | -8.12E-04 |
| 5 | 4.18E-04 |
| 6 | 2.22E+00 |
| 8 | 4.65E-02 |
| 9 | -2.08E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.81 | mm | 0.00724 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.03721), `bf`
  (calculated 1.86956). The patent means something else, or the number was misread.
- The field is the one the patent names for the invention as a whole, not next to the table.
