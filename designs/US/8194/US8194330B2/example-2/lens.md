# Wide-angle lens, 4 elements, 0.817 mm, f/2.8

- lens: US8194330B2/example-2
- source: US8194330B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.817
- f_number: 2.8
- half_field_deg: 110.9
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.817 mm at f/2.8, with a half field of
110.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 110.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.4039 | 1.4 | 1.77621 / 49.6 | element 1 |
| 2 | 4.0197 | 2.3446 | air |  |
| 3 | -1.3832 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | 11.292 | 0.4439 | air | asphere |
| 5 | 2.7871 | 1.9166 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -12.0251 | 0.378 | air | asphere |
| 7 | infinity | 0.265 | air | stop |
| 8 | -170.219 | 1.4993 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.9804 | 2.040902 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.29797E-01 | -9.91022E-02 | 8.0103E-03 | -5.16129E-04 | -2.90769E-03 | 1.44742E-03 | 1.1115E-04 |
| 4 | -1 | 6.94438E-01 | -5.31319E-01 | 3.38394E-01 | 3.03425E-01 | -1.4396E-01 | -2.4557E-01 | -3.81786E-02 |
| 5 | -1 | 2.95797E-01 | -3.42728E-01 | 3.53201E-01 | 4.79177E-02 | -3.63677E-01 | 2.99222E-01 | -1.06715E-01 |
| 6 | -1 | -3.95336E-04 | 1.73081E-01 | -2.0414E-01 | 4.60573E-03 | 4.123E-01 | -4.19193E-01 | -1.90717E-02 |
| 8 | -1 | 4.81496E-02 | -8.61064E-01 | 1.56878E+00 | 1.57942E+01 | -1.07866E+02 | 2.45302E+02 | -2.27814E+02 |
| 9 | -1 | 1.13022E-01 | -9.36783E-01 | 2.86567E+00 | -3.76363E+00 | 9.2675E-01 | 1.32579E+00 | 1.30203E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.6469E-05 | -1.22507E-05 | -2.95093E-06 | -1.42454E-06 | 8.97351E-07 | -4.36065E-08 | 3.21941E-08 |
| 4 | 7.73542E-02 | 5.18796E-02 | -1.28217E-02 | 8.9995E-03 | -6.89953E-03 | -4.38836E-03 | -1.56014E-03 |
| 5 | 3.64952E-02 | -2.74397E-02 | 3.30958E-03 | -4.10909E-03 | 4.6429E-03 | 2.89579E-03 | 1.90571E-03 |
| 6 | -2.17884E-01 | 2.55462E-01 | 5.50429E-01 | -3.12592E-01 | -1.6857E-01 | -8.23172E-02 | -1.98524E-02 |
| 8 | 3.17753E+02 | -1.48351E+01 | -5.08328E+03 | 1.22639E+04 | -5.27635E+03 | -8.33757E+02 | -2.59965E+04 |
| 9 | -1.22406E+00 | -4.82165E+00 | 5.93346E+00 | -1.29858E+00 | -2.53825E-02 | -7.14499E-01 | -3.66189E-03 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 3.43259E-09 | -4.33658E-09 | -6.2658E-10 | 2.31542E-10 |
| 4 | 6.05106E-04 | 3.03655E-04 | 8.52552E-04 | -3.61327E-04 |
| 5 | -2.55032E-03 | 6.50239E-05 | -5.77515E-04 | 3.84689E-04 |
| 6 | -1.8425E-01 | 3.35844E-01 | 7.923E-02 | -1.31083E-01 |
| 8 | 2.83987E+04 | 3.96506E+04 | -7.35167E+04 | 3.02507E+04 |
| 9 | 3.47034E-01 | -4.9596E-02 | 2.6506E-03 | -1.68873E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.817 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.041 | mm | 0.01 | printed | table 13 in text.md, a length in air |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
