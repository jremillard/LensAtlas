# Wide-angle lens, 10 elements, 2.425 mm, f/2.31

- lens: US10126534B2/example-3
- source: US10126534B2
- example: Example 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.425
- f_number: 2.31
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 6 aspheric surfaces. The focal length is 2.425 mm at f/2.31, with a half field
of 56 degrees.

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
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.55872 | 0.676 | 1.95906 / 17.47 | element 1 |
| 2 | 3.43525 | 1.258 | air |  |
| 3 | 56.34361 | 0.563 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 3.6822 | 2.697 | air | asphere |
| 5 | -8.38112 | 1.014 | 1.59282 / 68.62 | element 3 |
| 6 | 3.88057 | 0.291 | air |  |
| 7 | 4.75732 | 2.187 | 1.883 / 40.76 | element 4 |
| 8 | -7.43526 | 1.466 | air |  |
| 9 | infinity | 0.225 | air | stop |
| 10 | 16.05518 | 0.901 | 1.53112 / 55.3 | element 5, asphere |
| 11 | -4.71312 | 0.225 | air | asphere |
| 12 | -6.10781 | 0.58 | 1.72916 / 54.68 | element 6 |
| 13 | 3.56924 | 2.157 | 1.497 / 81.54 | element 7 |
| 14 | -5.1092 | 0.225 | air |  |
| 15 | 6.34282 | 2.007 | 1.53112 / 55.3 | element 8, asphere |
| 16 | -3.91665 | 0.225 | air | asphere |
| 17 | -6.02267 | 0.563 | 1.89286 / 20.36 | element 9 |
| 18 | 6.43128 | 2.359 | 1.497 / 81.54 | element 10 |
| 19 | -5.17001 | 3.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 6.8622883E-02 | -2.5046668E-02 | -3.9967733E-03 | 4.0062857E-03 | -5.3850326E-05 | -3.5599887E-04 |
| 4 | -6.1426957 | 1.867901E-03 | 7.9256994E-02 | 1.4390872E-03 | -2.4325185E-02 | 5.4112362E-03 | 4.4424823E-03 | -1.7945312E-03 |
| 10 | 0 | 3.1979301E-17 | -7.7359788E-03 | -6.8594487E-03 | 2.7929455E-03 | -3.6218995E-03 | 2.3109076E-03 | 1.1385312E-03 |
| 11 | 0 | -3.3666899E-17 | -9.6445245E-03 | -2.7623004E-03 | -3.2622984E-03 | 2.5480347E-03 | 3.651996E-03 | -5.6724128E-03 |
| 15 | 0 | 4.2655928E-18 | -4.6116698E-03 | 2.2007678E-04 | 1.0562675E-03 | -1.8206695E-03 | 1.184212E-03 | -2.2481451E-04 |
| 16 | 0 | 8.5311857E-18 | 3.6555112E-03 | -3.571518E-03 | 5.4521856E-03 | -4.7621299E-03 | 1.6920898E-03 | 3.3052739E-04 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 3 | 3.017913E-05 | 1.6710953E-05 | -2.6889001E-06 |
| 4 | -1.7467051E-04 | 1.3664239E-04 | -1.3417545E-05 |
| 10 | -2.8170239E-03 | 1.3900346E-03 | -2.8346564E-04 |
| 11 | 2.2116376E-03 | -6.1312055E-05 | -1.1695468E-04 |
| 15 | -1.3035129E-04 | 7.5241995E-05 | -1.122797E-05 |
| 16 | -5.0542219E-04 | 1.643246E-04 | -1.8554583E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.425 | mm | 0.0097 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
