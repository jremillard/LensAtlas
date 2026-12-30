# Wide-angle lens, 4 elements, 0.808 mm, f/2.8

- lens: US8611024B2/example-1
- source: US8611024B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.808
- f_number: 2.8
- half_field_deg: 107.8
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Fujifilm Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 0.808 mm at f/2.8, with a
half field of 107.8 degrees.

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
- Half field: 107.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.677 | 1.2 | 1.7762 / 49.6 | element 1 |
| 2 | 4.0484 | 2.5072 | air |  |
| 3 | -1.2226 | 1.1 | 1.53341 / 55.4 | element 2, asphere |
| 4 | -16.2573 | 0.4439 | air | asphere |
| 5 | 2.9517 | 2.11 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -8.6594 | 0.4301 | air | asphere |
| 7 | infinity | 0.2583 | air | stop |
| 8 | 11.4724 | 1.5978 | 1.53341 / 55.4 | element 4, asphere |
| 9 | -1.0494 | 1.847042 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1.0 | 3.43295E-01 | -9.78649E-02 | 8.70702E-03 | -5.6043E-04 | -2.99867E-03 | 1.43484E-03 | 1.11984E-04 |
| 4 | -1.0 | 7.28296E-01 | -5.32331E-01 | 3.77955E-01 | 2.84719E-01 | -1.92696E-01 | -2.36531E-01 | -2.96579E-02 |
| 5 | -1.0 | 3.04161E-01 | -2.73038E-01 | 2.70846E-01 | 3.9901E-02 | -3.58624E-01 | 3.05399E-01 | -9.97328E-02 |
| 6 | -1.0 | 2.73701E-02 | 1.56332E-01 | -3.38766E-01 | 8.59187E-02 | 5.41637E-01 | -4.28278E-01 | -8.97063E-02 |
| 8 | -1.0 | 8.89421E-02 | -1.2304E+00 | 2.6843E+00 | 1.68284E+01 | -1.15965E+02 | 2.59907E+02 | -2.60492E+02 |
| 9 | -1.0 | 9.90101E-02 | -8.75626E-01 | 2.82533E+00 | -4.02792E+00 | 1.60063E+00 | 9.17438E-01 | 1.26086E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.57905E-05 | -1.22159E-05 | -2.94983E-06 | -1.40611E-06 | 8.90612E-07 | -4.1641E-08 | 3.31963E-08 |
| 4 | 8.20296E-02 | 5.75094E-02 | -1.45946E-02 | 1.12291E-02 | -9.70787E-03 | -4.92171E-03 | -2.4022E-03 |
| 5 | 3.18463E-02 | -2.79721E-02 | 4.44773E-03 | -4.90633E-03 | 4.67031E-03 | 3.26695E-03 | 1.48792E-03 |
| 6 | -1.88562E-01 | 1.80257E-01 | 5.87518E-01 | -3.67626E-01 | -1.6845E-01 | 2.07888E-02 | -5.75812E-02 |
| 8 | 3.58071E+02 | 1.0336E+02 | -5.36953E+03 | 1.21601E+04 | -4.83741E+03 | -4.44322E+02 | -2.6728E+04 |
| 9 | -1.23462E+00 | -4.7985E+00 | 6.01088E+00 | -1.28388E+00 | -5.21086E-02 | -7.06317E-01 | -3.40115E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 3.00186E-09 | -4.33895E-09 | -6.35606E-10 | 2.36427E-10 |
| 4 | 1.09998E-03 | 9.07064E-04 | 6.17705E-04 | -3.70408E-04 |
| 5 | -2.27945E-03 | 1.07266E-04 | -5.93021E-04 | 3.58924E-04 |
| 6 | -1.92509E-01 | 3.67908E-01 | 2.78838E-02 | -1.08045E-01 |
| 8 | 2.74233E+04 | 4.17662E+04 | -7.45945E+04 | 3.03371E+04 |
| 9 | 3.52817E-01 | -5.07256E-02 | 9.06835E-03 | -1.82203E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.808 | mm | 0.006 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.847 | mm | 0.0074 | printed | table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the patent has 1 - K C² h² under the root, so its printed K = 0 is a parabola: K =
  -1 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it.
