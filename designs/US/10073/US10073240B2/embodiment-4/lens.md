# Wide-angle lens, 3 elements, 0.748 mm, f/2.2

- lens: US10073240B2/embodiment-4
- source: US10073240B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.748
- f_number: 2.2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 0.748 mm at f/2.2,
with a half field of 80 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.869173 | 3.76 | 1.565 / 58 | element 1, asphere |
| 2 | 2.301914347 | 9.325 | air | asphere |
| 3 | -5.095994046 | 2.45 | 1.661 / 20.4 | element 2, asphere |
| 4 | -3.325599349 | 2.414 | air | asphere |
| 5 | infinity | -0.088 | air | stop |
| 6 | 2.083029734 | 2.422 | 1.565 / 58 | element 3, asphere |
| 7 | -4.38946914 | 0.5 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0.246 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.789371 | 1.122448E-05 | -3.805297E-08 | -1.382262E-09 | -5.37559E-12 |
| 2 | -1.17553 | 6.031157E-03 | -7.461882E-05 | 7.024257E-06 | 6.108866E-07 |
| 3 | -0.01328151 | 1.078556E-03 | 5.548639E-04 | -2.442256E-05 | 5.350328E-07 |
| 4 | -2.022809 | 2.279475E-03 | -1.407536E-04 | 3.040304E-05 | -1.222577E-06 |
| 6 | -3.528113 | 5.611045E-02 | 2.053601E-02 | -1.000708E-01 | 1.12025E-01 |
| 7 | 3.701266 | 9.235173E-02 | 5.353699E-02 | -1.242256E-02 | 9.206557E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.747897 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.63 | mm | 0.037 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.24 | mm | 0.0739 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated 9.33888): focal length is at the 555 nm reference
  wavelength, index 1.661/20.4 is d line; at 555 nm it gives 9.24.
