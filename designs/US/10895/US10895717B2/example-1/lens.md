# Projection zoom lens with an image inside, 20 elements, 4.45 to 4.46 mm, f/2.39

- lens: US10895717B2/example-1
- source: US10895717B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 4.45 to 4.46
- f_number: 2.39
- half_field_deg: 65.6 to 65.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 20 elements with 4 aspheric surfaces. The
focal length is 4.45 to 4.46 mm at f/2.39, with a half field of 65.6 to 65.5 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 28. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d14 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 4.45 | 2.39 | 65.6 | 2.155 | 9.372 | 23.849 | 900.84 |
| 2 | 4.46 | 2.39 | 65.5 | 2.182 | 9.239 | 23.955 | infinity |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.6231 | 2.353 | 1.53158 / 55.08 | asphere |
| 2 | -14.6494 | 18.151 | air | asphere |
| 3 | 29.3157 | 1.388 | 1.83481 / 42.72 |  |
| 4 | 15.105 | 4.234 | air |  |
| 5 | 22.1596 | 0.851 | 1.90366 / 31.31 |  |
| 6 | 11.1209 | 7.386 | air |  |
| 7 | -59.7034 | 1.986 | 1.5168 / 64.20 |  |
| 8 | -30.5005 | 0.675 | air |  |
| 9 | -23.5865 | 1.856 | 1.6779 / 55.34 |  |
| 10 | 23.9225 | d10 | air |  |
| 11 | 269.7647 | 7.928 | 1.71736 / 29.52 |  |
| 12 | -36.0642 | d12 | air |  |
| 13 | 41.8684 | 10.052 | 1.8061 / 33.27 |  |
| 14 | -57.0989 | d14 | air |  |
| 15 | -879.1901 | 4.733 | 1.6779 / 55.34 |  |
| 16 | -13.5051 | 0.567 | 1.80518 / 25.42 |  |
| 17 | 25.6503 | 6.304 | 1.497 / 81.61 |  |
| 18 | -23.6332 | 2.4 | air |  |
| 19 | -8588.0665 | 3.403 | 1.80809 / 22.76 |  |
| 20 | -66.9352 | 1.977 | air |  |
| 21 | 47.9774 | 3.929 | 1.59282 / 68.62 |  |
| 22 | -227.9738 | 50.314 | air |  |
| 23 | -793.1999 | 4.253 | 1.80625 / 40.91 | asphere |
| 24 | -71.4167 | 41.398 | air | asphere |
| 25 | 145.341 | 6.237 | 1.54072 / 47.23 |  |
| 26 | -25.5094 | 1.135 | 1.8061 / 33.27 |  |
| 27 | -42.1856 | 35.719 | air |  |
| 28 | 43.1068 | 0.9 | 1.84666 / 23.78 |  |
| 29 | 34.8842 | 9.8 | air |  |
| 30 | -48.3806 | 0.707 | 1.8 / 29.84 |  |
| 31 | 37.4608 | 4.213 | 1.497 / 81.54 |  |
| 32 | -45.2521 | 0.113 | air |  |
| 33 | 47.2061 | 7.657 | 1.497 / 81.61 |  |
| 34 | -50.5951 | 17.691 | air |  |
| 35 | 53.526 | 2.673 | 1.89286 / 20.36 |  |
| 36 | 554.8675 | 12.786 | air |  |
| 37 | infinity | 49.915 | 1.51633 / 64.14 | plane plate |
| 38 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.308365999 | 9.155466703E-03 | -6.392135081E-04 | -2.137330555E-06 | 2.800283533E-06 | -1.01941489E-07 | -4.710968212E-09 | 3.370217708E-10 | 2.222022239E-12 | -5.222399228E-13 | 3.809755149E-15 | 4.537182764E-16 | -6.674942238E-18 | -2.260924546E-19 | 4.438254031E-21 | 6.032229619E-23 | -1.414696113E-24 | -6.672883011E-27 | 1.790687903E-28 |
| 2 | -5.10855926 | 8.838385815E-03 | -8.031724111E-04 | 2.80473266E-05 | -1.763200831E-06 | 4.134948991E-07 | -2.99133429E-08 | -1.108292021E-10 | 8.96633774E-11 | -1.921684539E-12 | -1.149939854E-13 | 3.929728234E-15 | 9.246969889E-17 | -4.827038933E-18 | 3.471417787E-21 | 1.590139756E-21 | 9.778044922E-24 | -8.801998355E-25 | 8.084288032E-27 |
| 23 | 0 | 4.211483997E-19 | -6.067090453E-07 | 2.048593964E-07 | 1.737837721E-07 | -4.084711136E-08 | 5.138832542E-09 | -3.83454898E-10 | 1.648329809E-11 | -2.936197599E-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 0 | -9.859163287E-20 | -3.099309164E-06 | 2.291297112E-07 | -1.36146056E-08 | 1.688049062E-08 | -3.323078899E-09 | 2.792399206E-10 | -1.06964768E-11 | 1.701687087E-13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 4.45 | mm | 0.0178 | printed | Table 1 |
| f_2 | focal length (absolute value) | position 2 | 4.46 | mm | 0.0178 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
