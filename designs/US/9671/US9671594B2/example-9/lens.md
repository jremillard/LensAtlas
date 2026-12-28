# Camera lens, 9 elements, 50.483 mm, f/1.5

- lens: US9671594B2/example-9
- source: US9671594B2
- example: Example 9, TABLE-US-00017 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.483
- f_number: 1.5
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements and 6 aspheric surfaces. The focal length is 50.483 mm at f/1.5, with a half field of 23.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.71764 | 5.685 | 1.81463 / 46.54 | element 1 |
| 2 | 780.64228 | 0.198 | air |  |
| 3 | 32.19017 | 4.858 | 1.88156 / 39.84 | element 2 |
| 4 | 201.15044 | 1.61 | 1.9984 / 15.08 | element 3 |
| 5 | 48.41798 | 0.8 | air |  |
| 6 | 41.18038 | 4.327 | 1.99834 / 27.84 | element 4, asphere |
| 7 | -73.05426 | 1.099 | 1.87408 / 40.59 | element 5 |
| 8 | 16.96746 | 3.749 | air | asphere |
| 9 | infinity | 10.56 | air | stop |
| 10 | -201.54555 | 2 | 1.8577 / 42.23 | element 6, asphere |
| 11 | -57.6467 | 2.919 | air | asphere |
| 12 | -41.14416 | 1.113 | 1.9984 / 15.08 | element 7 |
| 13 | -70.07454 | 6.715 | 1.826 / 44.7 | element 8 |
| 14 | -20.22356 | 7.696 | air |  |
| 15 | -46.15909 | 1.118 | 1.5318 / 49.04 | element 9, asphere |
| 16 | 94.00364 | 10 | air | asphere |
| 17 | infinity | 1 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.356 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 5.1869767E-05 | -7.8956674E-05 | 2.3016532E-05 | -4.4421512E-06 | 1.3604646E-07 | 9.9553381E-08 | -1.458738E-08 |
| 8 | -1 | -8.54405E-05 | 2.0807671E-05 | -2.3989883E-05 | 7.187099E-06 | -6.5549236E-07 | -2.2650437E-07 | 6.6573967E-08 |
| 10 | -1 | -1.0921228E-04 | 3.998421E-05 | -1.5626495E-05 | 1.064908E-06 | 3.2293344E-07 | -9.3716283E-08 | 6.8469825E-09 |
| 11 | -1 | 2.4166378E-04 | -1.7720883E-04 | 6.6272019E-05 | -8.1193847E-06 | -1.833808E-06 | 6.9473873E-07 | -4.4519697E-08 |
| 15 | -1 | 3.0888566E-04 | -4.5710773E-04 | 1.9013688E-05 | 7.313625E-06 | -6.5407456E-07 | -6.3703774E-08 | 1.0125826E-08 |
| 16 | -1 | -1.614315E-04 | -3.0015911E-04 | -4.3648178E-06 | 6.3091741E-06 | -8.6768829E-08 | -9.3933119E-08 | 5.1674546E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -3.0724857E-10 | 2.1895698E-10 | -1.035932E-11 | -1.4428703E-12 | 1.6016926E-13 | -7.4172266E-16 | -5.5913302E-16 |
| 8 | -2.4225115E-09 | -1.243264E-09 | 1.449836E-10 | 8.7073271E-12 | -2.4211028E-12 | 8.1601432E-14 | 1.0631337E-14 |
| 10 | 1.1345536E-09 | -1.9549545E-10 | -2.0532091E-11 | 6.4082437E-12 | -3.3737822E-13 | -1.9271037E-14 | 1.1325035E-15 |
| 11 | -1.1477865E-08 | 1.8832061E-09 | 3.9470065E-11 | -2.9747899E-11 | 2.1051046E-12 | 4.8231936E-14 | -1.1192312E-14 |
| 15 | 1.8040675E-10 | -8.1676822E-11 | 1.1284465E-12 | 3.7997515E-13 | -1.1514207E-14 | -1.0330674E-15 | 4.1657998E-17 |
| 16 | 6.8233299E-10 | -6.2294647E-11 | -2.3017757E-12 | 3.6248768E-13 | 9.9601072E-16 | -1.1351374E-15 | 1.614236E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | 1.9454278E-17 | 7.376349E-19 | -5.5861577E-20 | 9.2301389E-22 |
| 8 | -7.8256586E-16 | -1.2747925E-17 | 2.5434546E-18 | -6.2802457E-20 |
| 10 | 1.523154E-16 | -9.7157907E-18 | -1.5747975E-19 | 1.4697522E-20 |
| 11 | 1.3318003E-16 | 3.9153783E-17 | -2.2251175E-18 | 3.8131295E-20 |
| 15 | 1.5217216E-18 | -7.1479153E-20 | -9.438568E-22 | 4.8747436E-23 |
| 16 | 1.8499416E-18 | -4.4847402E-20 | -1.2269224E-21 | 3.7700645E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.483 | mm | 0.202 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
