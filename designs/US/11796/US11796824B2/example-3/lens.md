# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.39 to 2.47

- lens: US11796824B2/example-3
- source: US11796824B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1 to 1.1
- f_number: 2.39 to 2.47
- half_field_deg: 68.4 to 66.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Image forming optical
system, projection type display device, and imaging apparatus". It has 23 elements with 4 aspheric
surfaces. The focal length is 1 to 1.1 mm at f/2.39 to 2.47, with a half field of 68.4 to 66.5
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 31.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d24 | d27 | d40 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.39 | 68.4 | 19.5897 | 2.7933 | 0.4156 |
| 2 | 1.1 | 2.47 | 66.5 | 18.3388 | 3.2513 | 1.2085 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.8896 | 1.1208 | 1.53158 / 55.08 | asphere |
| 2 | -115.9852 | 0.8488 | air | asphere |
| 3 | 9.6318 | 0.3603 | 1.7725 / 49.60 |  |
| 4 | 4.8172 | 0.9955 | air |  |
| 5 | 7.2434 | 0.2502 | 1.84666 / 23.78 |  |
| 6 | 3.6775 | 1.0029 | air |  |
| 7 | 6.6702 | 0.2202 | 1.7725 / 49.60 |  |
| 8 | 2.9042 | 3.4089 | air |  |
| 9 | -4.0577 | 1.3618 | 1.48749 / 70.44 |  |
| 10 | -13.5204 | 0.0819 | air |  |
| 11 | -9.7773 | 1.4911 | 1.51742 / 52.43 |  |
| 12 | -6.392 | 0.4484 | air |  |
| 13 | 17.6262 | 1.0004 | 1.80518 / 25.45 |  |
| 14 | -64.0709 | 0.7458 | air |  |
| 15 | infinity | 0.9356 | 1.7725 / 49.60 |  |
| 16 | -11.8235 | 8.7708 | air |  |
| 17 | 7.5776 | 2.5095 | 1.497 / 81.61 |  |
| 18 | -7.5776 | 0.2602 | 1.84666 / 23.78 |  |
| 19 | 5.9843 | 3.2402 | 1.59282 / 68.62 |  |
| 20 | -8.6573 | 0.7438 | air |  |
| 21 | -14.2617 | 0.8006 | 1.51633 / 64.06 | asphere |
| 22 | -9.4806 | 5.2899 | air | asphere |
| 23 | 12.7876 | 1.6962 | 1.84666 / 23.78 |  |
| 24 | infinity | d24 | air |  |
| 25 | 10.7425 | 0.2001 | 1.84666 / 23.78 |  |
| 26 | 4.8597 | 1.5346 | 1.8061 / 33.27 |  |
| 27 | -41.2062 | d27 | air |  |
| 28 | -67.9167 | 0.1801 | 1.84666 / 23.78 |  |
| 29 | 4.1247 | 1.0073 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.9006 | air |  |
| 31 | infinity | 0.1363 | air | stop |
| 32 | 9.4289 | 0.6434 | 1.80518 / 25.42 |  |
| 33 | -14.8126 | 2.8544 | air |  |
| 34 | -4.9948 | 0.5411 | 1.713 / 53.87 |  |
| 35 | -3.7011 | 0.5904 | air |  |
| 36 | -3.1425 | 0.2001 | 1.79952 / 42.22 |  |
| 37 | 6.6324 | 1.3907 | 1.497 / 81.61 |  |
| 38 | -7.1929 | 0.1769 | air |  |
| 39 | 27.048 | 1.6356 | 1.497 / 81.54 |  |
| 40 | -4.7036 | d40 | air |  |
| 41 | 53.4429 | 1.0687 | 1.84666 / 23.78 |  |
| 42 | -19.7608 | 2.5674 | air |  |
| 43 | infinity | 4.6032 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0.6004 | 1.48749 / 70.44 | plane plate |
| 45 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.832134248 | 2.90677620147E-02 | -3.269418330625E-03 | 7.225874365129E-04 | -3.822258705591E-05 | -2.260729985462E-04 | 8.855193328886E-05 | -1.04142912197E-06 | -5.046646620662E-06 | 6.578257469128E-07 | 1.087513534552E-07 | -2.600501024437E-08 | -5.962743448256E-10 | 4.567098020681E-10 | -1.303439041577E-11 | -3.886528325337E-12 | 2.16551849912E-13 | 1.305302627213E-14 | -9.51088899629E-16 |
| 2 | -6.000006118 | 3.019741761502E-02 | -6.024948159679E-03 | 2.380075610872E-03 | -1.010606168745E-03 | 1.111369223068E-04 | 5.3647186128E-05 | -9.351231032293E-06 | -3.026282900604E-06 | 6.379192535189E-07 | 7.670692085368E-08 | -2.1217193859E-08 | -7.375797644743E-10 | 3.644749839804E-10 | -2.872605150011E-12 | -3.178866396444E-12 | 1.065091406867E-13 | 1.108972211837E-14 | -5.591029546859E-16 |
| 21 | 0 | 8.3808219079E-19 | 4.82627093874E-03 | -1.20937872377E-03 | 7.956414194127E-05 | 2.849684302349E-04 | -1.096329628903E-04 | -4.553144826868E-05 | 1.914252949533E-05 | 4.58766200058E-06 | -1.907964597799E-06 | -2.874822191036E-07 | 1.181443853803E-07 | 1.062833841395E-08 | -4.392331637264E-09 | -2.090591340029E-10 | 8.885053427059E-11 | 1.671935123338E-12 | -7.480794303268E-13 |
| 22 | 0 | -2.388717098699E-18 | 7.040835119453E-03 | -2.510632986038E-03 | 7.463645977771E-04 | 3.319112485584E-04 | -2.543497172143E-04 | -1.046250771162E-05 | 2.756189033687E-05 | -5.846123584646E-07 | -1.74877251956E-06 | 5.052107565628E-08 | 7.454937658422E-08 | -1.272341273543E-09 | -2.138848394581E-09 | 9.794370207079E-12 | 3.676690687416E-11 | 2.832209972213E-14 | -2.789196397935E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
