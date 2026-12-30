# Telephoto lens, 4 elements, 0.805 mm, f/2.8

- lens: US8189271B2/example-6
- source: US8189271B2
- example: Example 6, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.805
- f_number: 2.8
- half_field_deg: 7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It
has 4 elements and 6 aspheric surfaces. The focal length is 0.805 mm at f/2.8, with a half field of
7 degrees.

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
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.9693 | 1.1 | 1.7762 / 49.6 | element 1 |
| 2 | 4.2634 | 2.5372 | air |  |
| 3 | -1.5441 | 1.1 | 1.5334 / 55.4 | element 2, asphere |
| 4 | 9.2453 | 0.4439 | air | asphere |
| 5 | 3.0626 | 1.9056 | 1.61965 / 25.5 | element 3, asphere |
| 6 | -10.8856 | 0.6826 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | 65.0607 | 1.5676 | 1.5334 / 55.4 | element 4, asphere |
| 9 | -0.9742 | 1.987935 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.08746E-01 | -9.58528E-02 | 8.12715E-03 | -6.42901E-04 | -2.87343E-03 | 1.46564E-03 | 1.03817E-04 |
| 4 | -1 | 7.58219E-01 | -5.14886E-01 | 2.43705E-01 | 3.25136E-01 | -1.15516E-01 | -2.39981E-01 | -4.85307E-02 |
| 5 | -1 | 3.71626E-01 | -4.30582E-01 | 4.00929E-01 | 5.10653E-02 | -3.80937E-01 | 3.02342E-01 | -1.01779E-01 |
| 6 | -1 | 1.52682E-02 | 1.51791E-01 | -2.09959E-01 | 4.54238E-02 | 3.86937E-01 | -4.20148E-01 | -2.85916E-02 |
| 8 | -1 | 4.9513E-02 | -8.51843E-01 | 1.60428E+00 | 1.50496E+01 | -1.05674E+02 | 2.3801E+02 | -1.82366E+02 |
| 9 | -1 | 1.27588E-01 | -1.00038E+00 | 2.97736E+00 | -3.80323E+00 | 9.01559E-01 | 1.29408E+00 | 1.29762E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.61403E-05 | -1.20774E-05 | -2.97108E-06 | -1.41813E-06 | 8.96607E-07 | -4.65622E-08 | 3.25922E-08 |
| 4 | 7.34058E-02 | 5.00071E-02 | -1.25092E-02 | 8.84932E-03 | -6.32336E-03 | -2.93247E-03 | -1.74051E-03 |
| 5 | 3.68756E-02 | -2.49782E-02 | 8.59198E-04 | -6.57292E-03 | 4.06514E-03 | 3.21901E-03 | 2.36447E-03 |
| 6 | -2.29727E-01 | 2.43908E-01 | 5.86481E-01 | -3.20594E-01 | -9.6838E-02 | -1.01737E-01 | -1.01457E-01 |
| 8 | 2.18528E+02 | -5.80371E+01 | -4.94651E+03 | 1.29822E+04 | -6.3352E+03 | -2.1481E+03 | -2.41226E+04 |
| 9 | -1.08584E+00 | -4.86397E+00 | 5.7981E+00 | -1.25877E+00 | 1.16777E-02 | -6.30492E-01 | -3.92293E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 3.47366E-09 | -4.34125E-09 | -6.3478E-10 | 2.3557E-10 |
| 4 | 5.3492E-04 | 3.34232E-05 | 8.48748E-04 | -3.18205E-04 |
| 5 | -1.98438E-03 | 6.32528E-05 | -6.50616E-04 | 3.15776E-04 |
| 6 | -1.69356E-01 | 3.4923E-01 | 9.39323E-02 | -1.38148E-01 |
| 8 | 3.01333E+04 | 3.82003E+04 | -7.57968E+04 | 3.20108E+04 |
| 9 | 2.54806E-01 | -1.88165E-02 | 3.80863E-02 | -3.21156E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.805 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.852 | mm | 0.00741 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 1.98793). The
  patent means something else, or the number was misread.
