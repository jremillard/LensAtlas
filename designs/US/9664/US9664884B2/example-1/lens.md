# Wide-angle lens, 17 elements, 10 mm, f/1.9

- lens: US9664884B2/example-1
- source: US9664884B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 1.9
- half_field_deg: 51.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 17 elements and 6 aspheric surfaces. The focal length is 10 mm at f/1.9,
with a half field of 51.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.025 | 6.38 | 1.491 / 57.56 | element 1, asphere |
| 2 | -285.08 | 2.41 | air | asphere |
| 3 | 85.961 | 5.4 | 1.491 / 57.56 | element 2, asphere |
| 4 | 102.484 | 11.7 | air | asphere |
| 5 | 1131.589 | 2.45 | 1.79952 / 42.22 | element 3 |
| 6 | 26.255 | 20.36 | air |  |
| 7 | -77.802 | 3.78 | 1.58913 / 61.14 | element 4 |
| 8 | 66.732 | 7.53 | air |  |
| 9 | 356.45 | 8.84 | 1.56732 / 42.82 | element 5 |
| 10 | -50.682 | 2.45 | 1.58913 / 61.14 | element 6 |
| 11 | 5416.085 | 14.41 | air |  |
| 12 | 87.369 | 7.85 | 1.804 / 46.58 | element 7 |
| 13 | -102.642 | 19.39 | air |  |
| 14 | 87.817 | 4.91 | 1.8061 / 33.27 | element 8 |
| 15 | 1169.347 | 3.81 | air |  |
| 16 | -66.046 | 1.52 | 1.801 / 34.97 | element 9 |
| 17 | -313.068 | 19.19 | air |  |
| 18 | 47.031 | 5.75 | 1.497 / 81.54 | element 10 |
| 19 | -190.027 | 8.13 | air |  |
| 20 | 60.21 | 1.57 | 1.8061 / 40.92 | element 11, asphere |
| 21 | 24.011 | 1.47 | air | asphere |
| 22 | 32.973 | 11.09 | 1.497 / 81.54 | element 12 |
| 23 | -15.246 | 1.96 | 1.804 / 46.58 | element 13 |
| 24 | -77.177 | 0.98 | air |  |
| 25 | -84.374 | 2.51 | 1.804 / 46.58 | element 14 |
| 26 | 40.702 | 6.16 | 1.497 / 81.54 | element 15 |
| 27 | -44.575 | 0.3 | air |  |
| 28 | 81.957 | 9.47 | 1.497 / 81.54 | element 16 |
| 29 | -34.957 | 0.29 | air |  |
| 30 | 242.927 | 5.89 | 1.57099 / 50.8 | element 17 |
| 31 | -64.391 | 17.18 | air |  |
| 32 | infinity | 24.54 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.004005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.1511294 | 1.1408865E-17 | 2.5932106E-05 | 3.7859886E-06 | -5.404174E-07 | 2.9006908E-08 | -8.3970634E-10 | 1.235794E-11 |
| 2 | 27.35908 | -1.0335665E-17 | 3.9913358E-05 | 4.1167138E-06 | -4.439095E-07 | 1.0718728E-08 | -1.5876735E-10 | 1.5097045E-11 |
| 3 | -0.23824782 | 1.739464E-19 | 2.7909455E-05 | 3.5962453E-06 | -2.7409973E-07 | -1.0509789E-08 | 8.8694157E-10 | 9.1135123E-12 |
| 4 | 4.5791439 | 6.8737395E-20 | 1.9531778E-05 | 2.1584711E-06 | -1.5376847E-07 | -1.3644595E-08 | 9.7400545E-10 | 2.5126028E-11 |
| 20 | 0 | 0 | -3.1339207E-06 | 0 | -6.582328E-09 | 0 | 2.3976406E-10 | 0 |
| 21 | 0 | 0 | -6.9940057E-06 | 0 | -2.838545E-08 | 0 | 2.1861933E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6101027E-15 | -4.1094485E-15 | 8.8857803E-17 | -9.7408533E-19 | 5.4647838E-21 | -9.6378263E-25 | -2.6799893E-25 |
| 2 | -5.4058651E-13 | -3.475886E-16 | 2.7801389E-16 | -1.6510974E-18 | -8.0858106E-20 | 7.5458807E-22 | 1.123604E-23 |
| 3 | -1.4267662E-12 | 5.0578452E-15 | 1.224163E-15 | -1.3894452E-17 | -5.3516198E-19 | 8.6677171E-21 | 9.3713835E-23 |
| 4 | -2.5394194E-12 | -9.9343932E-15 | 3.2128011E-15 | -1.8613632E-17 | -1.9825199E-18 | 2.1155673E-20 | 4.8035222E-22 |
| 20 | -5.3725834E-14 | 0 | -1.2142973E-15 | 0 | -2.624202E-21 | 0 | 1.3552174E-24 |
| 21 | 4.5565083E-14 | 0 | -1.7339414E-15 | 0 | -3.1230212E-18 | 0 | 9.7298511E-26 |

| surface | A17 | A18 |
|---|---|---|
| 1 | 1.9033741E-27 | 0 |
| 2 | -1.3490795E-25 | 0 |
| 3 | -1.8220479E-24 | 0 |
| 4 | -6.3528755E-24 | 0 |
| 20 | 0 | 5.8724401E-30 |
| 21 | 0 | -1.5936287E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
