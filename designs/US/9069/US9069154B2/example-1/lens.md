# Wide-angle lens, 11 elements, 1 mm, f/2.6

- lens: US9069154B2/example-1
- source: US9069154B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: 58.69
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Projection lens and projection type
display device". It has 11 elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.6, with
a half field of 58.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.44098 | 0.77569 | 1.491 / 57.58 | element 1, asphere |
| 2 | -4.85512 | 1.32676 | air | asphere |
| 3 | 12.10841 | 0.30508 | 1.70154 / 41.24 | element 2 |
| 4 | 2.62359 | 1.41985 | air |  |
| 5 | -22.05826 | 0.21791 | 1.63854 / 55.38 | element 3 |
| 6 | 2.59521 | 2.35583 | air |  |
| 7 | 18.59076 | 0.21791 | 1.63854 / 55.38 | element 4 |
| 8 | 3.74506 | 0.92779 | 1.62004 / 36.26 | element 5 |
| 9 | -11.16012 | 0.16458 | air |  |
| 10 | 2.84425 | 1.3349 | 1.51742 / 52.43 | element 6 |
| 11 | -17.73845 | 1.32266 | air |  |
| 12 | infinity | -0.02427 | air | stop |
| 13 | -3.78119 | 0.17433 | 1.83481 / 42.73 | element 7 |
| 14 | 3.92501 | 0.04051 | air |  |
| 15 | 2.02802 | 0.85383 | 1.58313 / 59.46 | element 8, asphere |
| 16 | -3.3495 | 0.12224 | air | asphere |
| 17 | 11.93112 | 0.56269 | 1.497 / 81.54 | element 9 |
| 18 | -1.68391 | 0.02906 | air |  |
| 19 | -2.405 | 0.14528 | 1.834 / 37.16 | element 10 |
| 20 | 3.27349 | 0.71334 | 1.497 / 81.54 | element 11 |
| 21 | -1.97444 | 2.86089 | air |  |
| 22 | infinity | 0.15254 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.16194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 7.1321304E-02 | 1.8140593E-02 | -1.3147468E-02 | 2.175255E-03 | 8.116849E-05 | -2.8798139E-05 | -5.4268586E-06 |
| 2 | -1 | 7.6068846E-02 | -1.3803933E-03 | -3.4702252E-04 | -4.3248893E-04 | -5.233324E-05 | 1.0248983E-05 | 3.6093829E-06 |
| 15 | -0.29756785 | 0 | -7.0437671E-03 | 0 | -8.8449961E-03 | 0 | 1.2311124E-01 | 0 |
| 16 | -2.8201517 | 0 | 5.8478488E-02 | 0 | 1.0772767E-02 | 0 | -1.9305377E-02 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.514541E-08 | 1.4343865E-07 | 2.2322755E-08 | 4.7702575E-09 | -2.6524152E-09 | 2.9538462E-10 | -4.2987997E-11 |
| 2 | 1.0013731E-06 | -7.8314341E-08 | -1.4918061E-08 | -6.196902E-09 | 3.6199429E-10 | -1.4834477E-09 | 1.7882098E-10 |
| 15 | -2.7055496E-01 | 0 | 2.2131035E-01 | 0 | 1.398177E-02 | 0 | -8.2294199E-02 |
| 16 | 3.591392E-01 | 0 | -9.8338222E-01 | 0 | 1.1313234E+00 | 0 | -4.8463311E-01 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | 7.8571347E-13 | 3.4514891E-13 | 2.4449731E-13 | -3.3445492E-14 |
| 2 | 2.434004E-11 | 4.939994E-12 | 7.3225666E-13 | -3.5979861E-13 |
| 15 | 0 | 0 | 0 | 0 |
| 16 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
