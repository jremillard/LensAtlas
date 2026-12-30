# Projection zoom lens with an image inside, 19 elements, 4.42 to 4.45 mm, f/2.39

- lens: US10895717B2/example-3
- source: US10895717B2
- example: Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.42 to 4.45
- f_number: 2.39
- half_field_deg: 65.5 to 65.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 19 elements with 4 aspheric surfaces. The
focal length is 4.42 to 4.45 mm at f/2.39, with a half field of 65.5 to 65.3 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 27. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d14 | d16 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 4.42 | 2.39 | 65.5 | 1.697 | 13.869 | 25.85 | 901.017 |
| 2 | 4.45 | 2.39 | 65.3 | 1.745 | 13.622 | 26.049 | infinity |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.0994 | 2.7 | 1.53158 / 55.08 | asphere |
| 2 | -28.4069 | 5.554 | air | asphere |
| 3 | 31.7067 | 1.894 | 1.53158 / 55.08 | asphere |
| 4 | 91.329 | 2.676 | air | asphere |
| 5 | 25.3288 | 1.135 | 1.90525 / 35.04 |  |
| 6 | 13.0526 | 5.997 | air |  |
| 7 | 22.376 | 0.86 | 1.90366 / 31.31 |  |
| 8 | 11.6282 | 7.421 | air |  |
| 9 | -34.9625 | 3.421 | 1.80518 / 25.46 |  |
| 10 | -28.4069 | 0.42 | air |  |
| 11 | -25.2063 | 2.023 | 1.744 / 44.79 |  |
| 12 | 22.6892 | d12 | air |  |
| 13 | 71.915 | 7.496 | 1.6727 / 32.10 |  |
| 14 | -32.8022 | d14 | air |  |
| 15 | 44.3215 | 8.508 | 1.717 / 47.93 |  |
| 16 | -44.4384 | d16 | air |  |
| 17 | 99.3058 | 6.813 | 1.62041 / 60.29 |  |
| 18 | -16.1952 | 1.319 | 1.80518 / 25.46 |  |
| 19 | 22.3046 | 5.782 | 1.497 / 81.61 |  |
| 20 | -25.6427 | 1.361 | air |  |
| 21 | 56.296 | 4.307 | 1.7432 / 49.34 |  |
| 22 | -94.1581 | 42.92 | air |  |
| 23 | 44.1395 | 6.725 | 1.57099 / 50.80 |  |
| 24 | -83.2513 | 48.181 | air |  |
| 25 | 230.6899 | 6.812 | 1.51633 / 64.14 |  |
| 26 | -19.6511 | 1.701 | 1.72047 / 34.71 |  |
| 27 | -36.3846 | 33.985 | air |  |
| 28 | -48.8829 | 4.182 | 1.85026 / 32.27 |  |
| 29 | 39.2875 | 4.675 | 1.497 / 81.54 |  |
| 30 | -42.3326 | 0.114 | air |  |
| 31 | 48.6703 | 7.657 | 1.497 / 81.61 |  |
| 32 | -62.5296 | 4.534 | air |  |
| 33 | 58.843 | 2.444 | 1.89286 / 20.36 |  |
| 34 | 1429.2149 | 13.342 | air |  |
| 35 | infinity | 49.915 | 1.51633 / 64.14 | plane plate |
| 36 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.411871027 | 6.836874005E-03 | -4.109223304E-04 | -2.580352493E-06 | 1.383906854E-06 | -3.993381588E-08 | -1.775471962E-09 | 1.049869331E-10 | 6.030269592E-13 | -1.258705613E-13 | 9.226682307E-16 | 8.393405223E-17 | -1.206003154E-18 | -3.197033144E-20 | 6.132412541E-22 | 6.500507867E-24 | -1.501311023E-25 | -5.464761742E-28 | 1.461755983E-29 |
| 2 | -4.817354407 | 6.669162733E-03 | -4.629088389E-04 | 5.349887682E-06 | -4.906317383E-07 | 1.505629429E-07 | -7.790435595E-09 | -9.151464613E-11 | 1.607999766E-11 | -1.651112241E-13 | -1.473715168E-14 | 2.803983688E-16 | 8.830067249E-18 | -2.642248588E-19 | -7.443563797E-22 | 5.405452697E-23 | 7.37690522E-25 | -2.53094045E-26 | 1.546392104E-28 |
| 3 | -0.006473988 | -1.620385719E-03 | -1.529225278E-05 | 9.521796638E-06 | -1.168596988E-08 | -2.55107837E-08 | 1.342666424E-10 | 3.871756327E-11 | -2.759806176E-13 | -3.580800608E-14 | 2.886079082E-16 | 2.052121636E-17 | -1.746844665E-19 | -7.09636077E-21 | 6.17565717E-23 | 1.353537404E-24 | -1.184022377E-26 | -1.091724779E-28 | 9.512773779E-31 |
| 4 | -11.54286711 | -2.52026792E-03 | 2.475147979E-04 | 4.714794862E-06 | -1.000157678E-06 | 8.980484567E-09 | 2.409848958E-09 | -4.27076336E-11 | -3.569070227E-12 | 6.634677372E-14 | 3.351912654E-15 | -5.473236426E-17 | -2.002888448E-18 | 2.551350526E-20 | 7.378239162E-22 | -6.336737692E-24 | -1.527609073E-25 | 6.520511677E-28 | 1.35990139E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.42 | mm | 0.0177 | printed | Table 7 |
| f_2 | focal length | position 2 | 4.45 | mm | 0.0178 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "-3.56907" is read as -3.569070.
- The table was read by an AI from the text of the patent and traced before it was taken.
