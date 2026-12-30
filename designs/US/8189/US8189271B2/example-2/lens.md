# Wide-angle lens, 4 elements, 0.81 mm, f/2.8

- lens: US8189271B2/example-2
- source: US8189271B2
- example: Example 2, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.81
- f_number: 2.8
- half_field_deg: 109.9
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.81 mm at f/2.8, with a half field of
109.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.5461 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 109.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.3342 | 1.2 | 1.7762 / 49.6 | element 1 |
| 2 | 4.3591 | 2.7547 | air |  |
| 3 | -1.1555 | 1.1 | 1.53341 / 56 | element 2, asphere |
| 4 | 19.4375 | 0.4439 | air | asphere |
| 5 | 2.2213 | 2.018 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -104.0112 | 0.5133 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 22.3839 | 1.4881 | 1.53341 / 56 | element 4, asphere |
| 9 | -1.0113 | 2.039509 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.50294E-01 | -9.72821E-02 | 8.65927E-03 | -6.10211E-04 | -2.99113E-03 | 1.40933E-03 | 1.13704E-04 |
| 4 | -1.0 | 6.43251E-01 | -6.50208E-01 | 4.62908E-01 | 3.17922E-01 | -1.52932E-01 | -2.42588E-01 | -7.0101E-02 |
| 5 | -1.0 | 1.7768E-01 | -2.14842E-01 | 2.92142E-01 | 3.49672E-02 | -3.55096E-01 | 2.93952E-01 | -8.86525E-02 |
| 6 | -1.0 | -5.05897E-02 | 3.36147E-01 | -2.90104E-01 | -2.10587E-01 | 5.49449E-01 | -2.67797E-01 | 2.51945E-01 |
| 8 | -1.0 | -1.41831E-01 | 1.44314E+00 | -9.40466E+00 | 3.24715E+01 | -7.01874E+01 | 1.18628E+02 | -2.49235E+02 |
| 9 | -1.0 | 8.70918E-02 | -8.37384E-01 | 2.79326E+00 | -4.09048E+00 | 1.63382E+00 | 1.07367E+00 | 1.10332E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.52505E-05 | -1.1785E-05 | -2.93356E-06 | -1.40471E-06 | 8.96169E-07 | -4.38178E-08 | 3.30664E-08 |
| 4 | 8.33222E-02 | 5.58613E-02 | -1.11152E-02 | 1.66304E-02 | -8.7774E-03 | -5.87103E-03 | -3.19375E-03 |
| 5 | 2.94171E-02 | -3.22622E-02 | 7.75186E-03 | -5.99625E-03 | 5.52209E-03 | 3.52065E-03 | 1.50442E-03 |
| 6 | -1.05868E-01 | 7.72248E-02 | 6.23248E-02 | -5.12694E-01 | -4.22142E-01 | -1.2177E-02 | 1.32531E-01 |
| 8 | 5.18242E+02 | 4.30297E+02 | -5.90809E+03 | 1.18177E+04 | -4.93107E+03 | 8.73618E+02 | -2.79746E+04 |
| 9 | -1.31329E+00 | -4.73879E+00 | 6.12416E+00 | -1.36709E+00 | -7.15764E-02 | -6.27533E-01 | 8.8629E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.91481E-09 | -4.34611E-09 | -6.61438E-10 | 2.44821E-10 |
| 4 | 9.9907E-04 | 8.32079E-04 | 6.92359E-04 | -3.47564E-04 |
| 5 | -2.06784E-03 | -3.62531E-04 | -5.1334E-04 | 3.8394E-04 |
| 6 | -1.93314E-01 | 1.76351E+00 | -3.31548E-01 | -6.25614E-01 |
| 8 | 2.71419E+04 | 5.03876E+04 | -9.03548E+04 | 3.84001E+04 |
| 9 | -1.56858E-01 | 4.62596E-01 | -1.82878E-01 | -3.00311E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.81 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 2.040 | mm | 0.0082 | printed | table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has 1 - K C² h² under the root, so its printed K = 0 is a parabola: K =
  -1 here.
- The exponent of A9 of surface 9 is broken in the patent text (1.10332E-400); the sister examples
  have E+00 there.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. 
