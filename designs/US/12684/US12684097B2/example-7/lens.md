# Wide projection lens with intermediate picture

- lens: US12684097B2/example-7
- source: US12684097B2
- example: Example 7, tables 25A to 27 in text.md
- type: projection lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens that forms an intermediate picture inside. The screen is on the side of surface
1, the display behind the last surface. By FUJIFILM Corporation, from the patent "Image forming
optical system, projection type display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 34.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d24 | d26 | d31 | d33 | d39 | d45 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.05 | 2.4 | 70.6 | 9.28 | 18.8 | 1.6 | 8.41 | 1.72 | 0.1972 |
| 2 | -4.66 | 2.58 | 68 | 0.51 | 20.48 | 5.3 | 2.33 | 11.18 | 0.1972 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.6157 | 4.0009 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -24.7934 | 8 | air | asphere |
| 3 | 52.0365 | 1.7183 | 1.8919 / 37.13 | element 2 |
| 4 | 17.9588 | 6.7548 | air |  |
| 5 | 56.661 | 1 | 1.83481 / 42.74 | element 3 |
| 6 | 14.1039 | 11.0609 | air |  |
| 7 | -23.8425 | 6.5 | 1.58913 / 61.13 | element 4 |
| 8 | -35.128 | 5.2229 | air |  |
| 9 | -22.9585 | 4.1681 | 1.48749 / 70.44 | element 5 |
| 10 | -38.414 | 2.304 | air |  |
| 11 | 641.903 | 4.2611 | 1.48749 / 70.44 | element 6 |
| 12 | -28.3969 | 19.7628 | air |  |
| 13 | 60.6983 | 1.9616 | 1.84666 / 23.78 | element 7 |
| 14 | infinity | 41.7263 | air |  |
| 15 | 36.7331 | 9.9395 | 1.58913 / 61.13 | element 8 |
| 16 | -31.0542 | 1.1 | 1.84666 / 23.78 | cemented, element 9 |
| 17 | 25.7764 | 12.7242 | 1.497 / 81.61 | cemented, element 10 |
| 18 | -33.3333 | 0.2 | air |  |
| 19 | -55.8462 | 3.2703 | 1.51007 / 56.24 | element 11, asphere |
| 20 | -31.8968 | 20.0469 | air | asphere |
| 21 | 29.8254 | 5.1315 | 1.5168 / 64.2 | element 12 |
| 22 | 48.3278 | 68.5344 | air |  |
| 23 | -29.8212 | 4.1806 | 1.51007 / 56.24 | element 13, asphere |
| 24 | -32.341 | d24 | air | asphere |
| 25 | 91.4448 | 5.5785 | 1.804 / 46.53 | element 14 |
| 26 | -94.8015 | d26 | air |  |
| 27 | 58.839 | 1 | 1.84666 / 23.78 | element 15 |
| 28 | 18.707 | 5.8312 | 1.60562 / 43.71 | cemented, element 16 |
| 29 | -571.9766 | 5.5086 | air |  |
| 30 | 2073.8039 | 3.0516 | 1.54814 / 45.78 | element 17 |
| 31 | -34.2355 | d31 | air |  |
| 32 | -43.6933 | 1.0666 | 1.80518 / 25.46 | element 18 |
| 33 | -130.3348 | d33 | air |  |
| 34 | infinity | 13.6056 | air | stop |
| 35 | -15.7462 | 0.95 | 1.7725 / 49.6 | element 19 |
| 36 | 31.3828 | 5.1345 | 1.497 / 81.61 | cemented, element 20 |
| 37 | -26.6009 | 0.201 | air |  |
| 38 | 147.6832 | 8.1395 | 1.497 / 81.61 | element 21 |
| 39 | -19.5755 | d39 | air |  |
| 40 | 118.2224 | 1.923 | 1.84666 / 23.78 | element 22 |
| 41 | 319.0508 | 0.1008 | air |  |
| 42 | 90.301 | 3.2453 | 1.84666 / 23.78 | element 23 |
| 43 | -176.8956 | 12 | air |  |
| 44 | infinity | 26.05 | 1.51633 / 64.14 | element 24 |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 | A21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.62182769 | 3.8383286E-03 | -9.1338843E-05 | -9.2642946E-06 | 6.1979184E-07 | -1.2013722E-09 | -1.0289975E-09 | 2.4603555E-11 | 7.5394098E-13 | -3.5418247E-14 | -1.3875271E-16 | 2.4269892E-17 | -1.4448904E-19 | -9.0477567E-21 | 1.0287934E-22 | 1.7734342E-24 | -2.6566534E-26 | -1.4403762E-28 | 2.5420114E-30 | 0 |
| 2 | -2.5355807 | 4.1488459E-03 | -2.3934025E-04 | 1.7407229E-05 | -1.3112112E-06 | 5.7395918E-08 | -1.2369484E-09 | -8.2624924E-12 | 1.7199913E-12 | -5.4804872E-14 | 2.4498811E-16 | 2.5351261E-17 | -4.1895134E-19 | -1.172968E-20 | 6.3495989E-22 | -1.3900584E-23 | 1.7876263E-25 | -1.3330589E-27 | 4.5847762E-30 | 0 |
| 19 | -2.5858446 | 0 | -3.1436112E-06 | 1.8988477E-06 | 7.1757499E-07 | -3.9723233E-08 | -1.1179392E-09 | -1.4712815E-09 | 1.566213E-10 | 1.1495137E-11 | -1.8199602E-12 | -1.2111742E-14 | 8.494724E-15 | -1.3113249E-16 | -1.9838931E-17 | 5.2772279E-19 | 2.3110316E-20 | -7.7451336E-22 | -1.0716205E-23 | 4.1120282E-25 |
| 20 | 0.5000003 | 0 | 7.6973804E-06 | 8.5277807E-06 | -9.7103093E-07 | 1.4549716E-07 | -1.4673944E-09 | -3.0192864E-09 | 2.420371E-10 | 1.5271251E-11 | -2.2399054E-12 | -1.0041288E-14 | 9.1007465E-15 | -1.472354E-16 | -1.919129E-17 | 5.1715263E-19 | 2.0568448E-20 | -6.94025E-22 | -8.8791568E-24 | 3.4253753E-25 |
| 23 | 0.1231593 | 0 | 2.7980397E-05 | 3.3011358E-07 | -5.5218352E-08 | -1.9661014E-09 | 1.1311924E-10 | 9.1972123E-12 | 1.2024901E-13 | -2.736778E-14 | -9.6453886E-16 | 3.7099297E-17 | 1.4138423E-18 | -1.8144292E-20 | -6.3616164E-22 | 0 | 0 | 0 | 0 | 0 |
| 24 | 0.010787 | 0 | 2.1082832E-05 | 1.0088926E-07 | -2.5617355E-09 | -2.0688133E-09 | -1.7786537E-10 | 2.1945902E-11 | 4.8976352E-13 | -6.7870971E-14 | -4.6364679E-16 | 8.4657946E-17 | 8.2628331E-20 | -3.7566623E-20 | 7.3930362E-23 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -4.05 | mm | 0.012 | printed | Example 7, tables 25A to 27 in text.md |
| f_2 | focal length | position 2 | -4.66 | mm | 0.014 | printed | Example 7, tables 25A to 27 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.1972 | mm | 0.07 | printed | Example 7, tables 25A to 27 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.1972 | mm | 0.07 | printed | Example 7, tables 25A to 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms from A21 on are printed for two surfaces only, without telling which. They belong to
  surfaces 19 and 20: only so the picture is sharp.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
