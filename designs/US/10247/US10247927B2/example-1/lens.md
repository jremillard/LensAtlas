# Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99

- lens: US10247927B2/example-1
- source: US10247927B2
- example: Example 1, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.03 to 5.53
- f_number: 1.99
- half_field_deg: 70.7 to 68.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus". It has 22 elements with 6 aspheric surfaces. The focal
length is 5.03 to 5.53 mm at f/1.99, with a half field of 70.7 to 68.9 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 31. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d27 | d29 | d38 | d42 |
|---|---|---|---|---|---|---|---|
| 1 | 5.03 | 1.99 | 70.7 | 8.53 | 34.57 | 11.35 | 5.427587 |
| 2 | 5.53 | 1.99 | 68.9 | 0.5 | 39.72 | 14.23 | 5.425602 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.5556 | 3.6104 | 1.491 / 57.58 | asphere |
| 2 | -140.5249 | 3.0032 | air | asphere |
| 3 | 70.9448 | 2.899 | 1.7645 / 49.10 |  |
| 4 | 34.7489 | 11.042 | air |  |
| 5 | 95.6805 | 2.0992 | 1.834 / 37.16 |  |
| 6 | 24.2804 | 12.1933 | air |  |
| 7 | -380.9225 | 1.6001 | 1.762 / 40.10 |  |
| 8 | 32.6549 | 10.5328 | air |  |
| 9 | 93.6208 | 5.0465 | 1.491 / 57.58 | asphere |
| 10 | 69.0659 | 8.3787 | air | asphere |
| 11 | 666.5544 | 9.841 | 1.74077 / 27.76 |  |
| 12 | -110.7857 | 1.0004 | air |  |
| 13 | 569.9588 | 7.1104 | 1.72047 / 34.71 |  |
| 14 | -54.8296 | 52.5342 | air |  |
| 15 | 50.1079 | 8.7604 | 1.53775 / 74.70 |  |
| 16 | -59.3329 | 1.9619 | air |  |
| 17 | 70.042 | 12.5563 | 1.55352 / 71.72 |  |
| 18 | -29.2118 | 2.0438 | 1.80518 / 25.42 |  |
| 19 | 24.5774 | 9.9222 | 1.497 / 81.54 |  |
| 20 | -85.6207 | 12.7409 | air |  |
| 21 | -63.3374 | 5.9993 | 1.491 / 57.58 | asphere |
| 22 | -46.3944 | 1.3031 | air | asphere |
| 23 | 65.0104 | 8.0739 | 1.84666 / 23.78 |  |
| 24 | -134.183 | 81.0194 | air |  |
| 25 | -135.5209 | 2.9999 | 1.80518 / 25.42 |  |
| 26 | 98.5455 | 15.9079 | 1.58144 / 40.89 |  |
| 27 | -51.0815 | d27 | air |  |
| 28 | 89.864 | 8.519 | 1.79952 / 42.22 |  |
| 29 | -197.1837 | d29 | air |  |
| 30 | 25.2844 | 4.8921 | 1.83481 / 42.72 |  |
| 31 | 155.0645 | 1.2379 | air |  |
| 32 | 243.4932 | 1.3965 | 1.74 / 28.30 |  |
| 33 | 17.7616 | 10.7156 | air |  |
| 34 | -21.7589 | 2.947 | 1.84666 / 23.78 |  |
| 35 | 101.9458 | 7.6968 | 1.53775 / 74.70 |  |
| 36 | -31.4787 | 2.3593 | air |  |
| 37 | 259.3644 | 6.3063 | 1.53775 / 74.70 |  |
| 38 | -33.8771 | d38 | air |  |
| 39 | 68.0274 | 5.5625 | 1.89286 / 20.36 |  |
| 40 | -273.9339 | 16 | air |  |
| 41 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2613865 | 5.3252094E-04 | 2.029739E-05 | -1.652327E-06 | 2.8815385E-08 | 6.2512532E-10 | -3.0147165E-11 | 1.1126358E-13 | 1.3526798E-14 | -2.2221722E-16 | -1.8949879E-18 | 7.4517786E-20 | -2.5351522E-22 | -8.0272121E-24 | 6.6047251E-26 | 0 |
| 2 | -8.3647229 | 9.0520282E-04 | -1.6495158E-04 | 3.4549338E-05 | -4.9051872E-06 | 4.8378086E-07 | -3.3941644E-08 | 1.725928E-09 | -6.4350061E-11 | 1.7607235E-12 | -3.4943546E-14 | 4.8920052E-16 | -4.5779117E-18 | 2.5687584E-20 | -6.5340741E-23 | 0 |
| 9 | 0 | 2.4960913E-20 | -4.7673669E-05 | 1.618303E-06 | 2.0457961E-07 | -1.7912796E-08 | -2.1352629E-10 | 6.3012028E-11 | -9.6550235E-13 | -7.3151323E-14 | 2.0242145E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -3.494355E-05 | 2.1648028E-06 | 6.1294107E-08 | -1.271202E-08 | 2.3129984E-10 | 2.753534E-11 | -9.4071968E-13 | -1.8880601E-14 | 8.1613578E-16 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | -2.0764164E-20 | 3.5318163E-05 | -1.0575496E-06 | -3.2094699E-07 | 1.6696584E-08 | 1.3220701E-09 | -1.0868171E-10 | -3.0848016E-12 | 3.6838047E-13 | 2.592406E-15 | -7.0453632E-16 | 2.5538834E-18 | 7.2724879E-19 | -3.8636829E-21 | -3.137121E-22 |
| 22 | 0 | 2.074866E-20 | 7.5174011E-05 | -3.3944156E-06 | -1.806246E-07 | 2.0064832E-08 | 1.2158935E-10 | -5.8116789E-11 | 2.2268815E-13 | 1.0314975E-13 | -6.2465689E-16 | -1.0775468E-16 | 7.0087156E-19 | 5.9690137E-20 | -3.0180136E-22 | -1.3386739E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | Table 1 |
| f_2 | focal length | position 2 | 5.53 | mm | 0.0221 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
