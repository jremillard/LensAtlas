# Zoom lens, 8 elements, 4.5 to 12.9 mm, f/2.1 to 3.7

- lens: US7522346B2/example-3
- source: US7522346B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.9
- f_number: 2.1 to 3.7
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Imaging device and digital camera using the
imaging device". It has 8 elements and 5 aspheric surfaces. The focal length is 4.5 to 12.9 mm at
f/2.1 to 3.7, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 2.1 | 3 | 1 | 10.752 | 2.179 | 1.453 | 0.749213 |
| 2 | 7.9 | 2.8 | not given | 3.596 | 3.53 | 7.261 | 0.996 | 0.748523 |
| 3 | 12.9 | 3.7 | not given | 1 | 0.969 | 12.815 | 0.6 | 0.746226 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4101.218 | 0.7 | 1.78589 / 44.2 | element 1 |
| 2 | 19.552 | 0.9 | air |  |
| 3 | infinity | 8 | 1.84666 / 23.82 |  |
| 4 | infinity | d4 | air |  |
| 5 | 56.521 | 0.8 | 1.57501 / 41.49 | element 2, asphere |
| 6 | 4.357 | 1.021 | air | asphere |
| 7 | 7.895 | 1.6 | 1.84666 / 23.82 | element 3 |
| 8 | 21.921 | d8 | air |  |
| 9 | infinity | 0.65 | air | stop |
| 10 | 5.274 | 4.755 | 1.7545 / 51.57 | element 4 |
| 11 | -9.977 | 0.01 | 1.514 / 42.83 | element 5 |
| 12 | -9.977 | 0.8 | 1.84666 / 23.82 | element 6 |
| 13 | 15.094 | d13 | air | asphere |
| 14 | -25 | 3.2 | 1.5251 / 56.38 | element 7, asphere |
| 15 | -5.767 | d15 | air | asphere |
| 16 | 10.099 | 0.983 | 1.70055 / 30.11 | element 8 |
| 17 | 6.767 | 0.948 | air |  |
| 18 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.4053024E-04 | -4.5582866E-05 | 5.6807258E-06 | -2.1748168E-07 |
| 6 | 0 | -1.9077667E-03 | -4.5431102E-05 | -1.7609821E-06 | -2.6911785E-09 |
| 13 | 0 | 2.4256912E-03 | 1.3113475E-04 | -1.9935678E-06 | 2.0427432E-06 |
| 14 | 0 | -7.6241384E-04 | -4.5684352E-05 | 7.4367662E-06 | 1.739583E-07 |
| 15 | 0 | 1.6617833E-03 | -9.7370809E-05 | 8.3998804E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 7.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 12.9 | mm | 0.0516 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
