# Miniature camera lens, 5 elements, 3.04 mm, f/1.9

- lens: US11262543B2/example-2
- source: US11262543B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 1.9
- half_field_deg: 43.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
six lenses of +−++0− refractive powers". It has 5 elements and 12 aspheric surfaces. The focal
length is 3.06 mm at f/1.9, with a half field of 43.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.105 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air |  |
| 2 | 2.0833 | 0.4373 | 1.544 / 55.86 | element 1, asphere |
| 3 | 7.2579 | 0.2052 | air | asphere |
| 4 | 5.0757 | 0.2026 | 1.661 / 20.37 | element 2, asphere |
| 5 | 2.3903 | 0.1429 | air | asphere |
| 6 | 3.4797 | 0.4761 | 1.535 / 55.66 | element 3, asphere |
| 7 | -9.873 | 0.4114 | air | asphere |
| 8 | -2.7874 | 0.4578 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.1789 | 0.0327 | air | asphere |
| 10 | infinity | 0.3053 | 1.661 / 20.37 | asphere |
| 11 | infinity | 0.15 | air | asphere |
| 12 | 1.3638 | 0.3587 | 1.535 / 55.66 | element 5, asphere |
| 13 | 0.7042 | 0.5 | air | asphere |
| 14 | infinity | 0.11 | 1.617 / 64.2 |  |
| 15 | infinity | 0.5124 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.360112 | -8.86883E-03 | 7.114689E-01 | -9.280046E+00 | 6.184733E+01 | -2.391505E+02 | 5.567191E+02 | -7.70664E+02 |
| 3 | 0 | -1.932386E-01 | 1.034073E+00 | -7.211921E+00 | 3.218557E+01 | -9.2431E+01 | 1.676546E+02 | -1.86453E+02 |
| 4 | 0.3178645 | -4.049923E-01 | 6.032665E-01 | -1.544835E+00 | 6.139947E+00 | -2.318404E+01 | 5.469264E+01 | -7.719705E+01 |
| 5 | -3.439155 | -4.024015E-01 | 6.594259E-01 | -6.281904E-01 | -7.372985E-01 | 4.179154E+00 | -9.443783E+00 | 1.21762E+01 |
| 6 | -0.6438314 | -2.546218E-01 | 8.010714E-01 | -2.872221E+00 | 5.68838E+00 | -4.21876E+00 | -4.58273E+00 | 1.118712E+01 |
| 7 | 0 | -9.240884E-02 | -2.197909E-01 | 2.004978E+00 | -8.246968E+00 | 1.816167E+01 | -2.343956E+01 | 1.76616E+01 |
| 8 | 4.15 | -2.530423E-01 | 2.988708E-01 | 1.812122E+00 | -8.195131E+00 | 1.537494E+01 | -1.59557E+01 | 9.615552E+00 |
| 9 | -1.141638 | -2.720354E-01 | 1.255732E+00 | -2.870055E+00 | 3.977982E+00 | -3.776199E+00 | 2.585908E+00 | -1.176843E+00 |
| 10 | 0 | 4.020827E-01 | -2.322801E-01 | -1.036581E+00 | 2.178238E+00 | -2.052127E+00 | 1.104073E+00 | -3.501518E-01 |
| 11 | 0 | 8.414581E-01 | -1.710434E+00 | 1.731843E+00 | -1.089645E+00 | 4.445158E-01 | -1.168013E-01 | 1.878252E-02 |
| 12 | -0.6226082 | -3.398405E-01 | -1.930614E-02 | 1.803382E-02 | 8.550935E-02 | -7.747342E-02 | 2.945421E-02 | -5.588575E-03 |
| 13 | -3.703984 | -1.80477E-01 | 3.990088E-02 | 4.432104E-02 | -4.397914E-02 | 1.905348E-02 | -4.785959E-03 | 7.163987E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 5.84713E+02 | -1.87381E+02 |
| 3 | 1.164196E+02 | -3.155062E+01 |
| 4 | 6.090753E+01 | -2.107985E+01 |
| 5 | -8.27524E+00 | 2.277558E+00 |
| 6 | -7.846053E+00 | 1.93686E+00 |
| 7 | -7.199037E+00 | 1.230448E+00 |
| 8 | -3.16451E+00 | 4.404827E-01 |
| 9 | 3.041706E-01 | -3.304377E-02 |
| 10 | 6.121249E-02 | -4.559457E-03 |
| 11 | -1.63676E-03 | 5.620585E-05 |
| 12 | 6.122598E-04 | -2.634533E-05 |
| 13 | -5.945931E-05 | 2.114185E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0367 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal length is 3.031 mm, 1.0 % below the printed 3.06 mm. The rounded indices of
  the table are the reason: with 1.546 for 1.55, 1.666 for 1.67 and so on it is 3.067 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
