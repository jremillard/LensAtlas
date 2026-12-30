# Projection lens with an image inside, 23 elements, 4.63 mm, f/2.43

- lens: US12164088B2/example-1
- source: US12164088B2
- example: Example 1, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.63
- f_number: 2.43
- half_field_deg: 71.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Projection lens and projection
apparatus". It has 23 elements with 4 aspheric surfaces. The focal length is 4.63 mm at f/2.43, with
a half field of 71.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 695 from surface 1.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 71.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.0202 | 2.0009 | 1.7725 / 49.60 |  |
| 2 | 27.2177 | 3.8083 | air |  |
| 3 | infinity | 2.0005 | 1.58313 / 59.46 | asphere |
| 4 | 25 | 3.5037 | air | asphere |
| 5 | 25.4501 | 1.2 | 1.84666 / 23.78 |  |
| 6 | 17.5678 | 4.7329 | air |  |
| 7 | 32.4789 | 1.1 | 1.7725 / 49.60 |  |
| 8 | 12.6389 | 14.5713 | air |  |
| 9 | -17.7556 | 1.8006 | 1.48749 / 70.44 |  |
| 10 | -48.6749 | 1.9577 | air |  |
| 11 | -17.6053 | 5.2593 | 1.51742 / 52.43 |  |
| 12 | -20.4046 | 2.2655 | air |  |
| 13 | 92.1304 | 6.3517 | 1.8061 / 33.27 |  |
| 14 | -71.6634 | 3.8334 | air |  |
| 15 | 98.7208 | 2.991 | 1.7432 / 49.34 |  |
| 16 | -107.0506 | 35.0956 | air |  |
| 17 | 34.9374 | 12.9781 | 1.497 / 81.54 |  |
| 18 | -24.8173 | 1.3015 | 1.84666 / 23.78 |  |
| 19 | 106.6003 | 0.101 | air |  |
| 20 | 50.5182 | 1.2923 | 1.84666 / 23.78 |  |
| 21 | 28.7914 | 17.0091 | 1.497 / 81.54 |  |
| 22 | -33.423 | 6.6194 | air |  |
| 23 | -33.1051 | 3.1385 | 1.58313 / 59.46 | asphere |
| 24 | -28.1405 | 13.0827 | air | asphere |
| 25 | 72.4421 | 9.9636 | 1.80518 / 25.45 |  |
| 26 | -143.6659 | 102.6638 | air |  |
| 27 | 48.8217 | 1.5003 | 1.84666 / 23.78 |  |
| 28 | 25.6921 | 6.967 | 1.801 / 34.97 |  |
| 29 | -5954.2376 | 18.934 | air |  |
| 30 | 139.0588 | 0.9231 | 1.84666 / 23.78 |  |
| 31 | 25.0858 | 7.9683 | 1.5168 / 64.20 |  |
| 32 | -100.4339 | 1.7701 | air |  |
| 33 | 62.1521 | 2.4857 | 1.80518 / 25.42 |  |
| 34 | -1224.9959 | 0 | air |  |
| 35 | infinity | 14.9361 | air | stop |
| 36 | -20.7568 | 0.9231 | 1.7725 / 49.60 |  |
| 37 | 24.8043 | 5.8984 | 1.497 / 81.54 |  |
| 38 | -32.671 | 3.7259 | air |  |
| 39 | 114.1082 | 7.9649 | 1.497 / 81.54 |  |
| 40 | -23.4897 | 2.0001 | air |  |
| 41 | 113.4435 | 3.3892 | 1.84666 / 23.78 |  |
| 42 | -180.5251 | 12.718 | air |  |
| 43 | infinity | 26.05 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 1.90619453E-03 | -3.95764342E-04 | 3.66328881E-05 | 1.78919716E-06 | -4.36343346E-07 | 1.38535397E-08 | 1.25052875E-09 | -9.16509111E-11 | -5.19676916E-13 | 2.11636512E-13 | -3.94929389E-15 | -2.19440182E-16 | 8.30044149E-18 | 6.89877752E-20 | -6.65802094E-21 | 4.21495427E-23 | 1.96968905E-24 | -2.67730424E-26 |
| 4 | -1.598339733 | 2.11598116E-03 | -4.75092928E-04 | 4.10359235E-05 | 1.58950366E-06 | -2.28162357E-07 | -8.14059571E-09 | 9.76383471E-10 | 1.53917661E-11 | -2.11042644E-12 | -2.27683595E-14 | 2.67311865E-15 | 3.26596921E-17 | -2.02012554E-18 | -3.49339193E-20 | 8.37110599E-22 | 2.11501358E-23 | -1.47932574E-25 | -5.19706411E-27 |
| 23 | -2.11870842 | 0 | 1.42519056E-04 | -1.98022863E-05 | 1.39469058E-06 | 1.05709969E-07 | -1.65686835E-08 | -4.29853973E-10 | 9.05705644E-11 | 1.36851479E-12 | -2.57109992E-13 | -9.42766682E-15 | 6.21607996E-16 | 3.73089342E-17 | -1.56412518E-18 | -6.22524164E-20 | 2.4556273E-21 | 3.69570345E-23 | -1.50385101E-24 |
| 24 | -2.0436436 | 0 | 1.4014629E-04 | -1.29768358E-05 | -3.38628321E-09 | 2.25565767E-07 | -1.21482952E-08 | -1.66405721E-09 | 1.21364329E-10 | 5.82704856E-12 | -5.36540603E-13 | -1.11840449E-14 | 1.33447922E-15 | 1.19751396E-17 | -1.96732812E-18 | -6.28222168E-21 | 1.6183193E-21 | 9.2118952E-25 | -5.73149444E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 4.63 | mm | 0.0185 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "2.3.78" is read as 23.78.
- Printed with a fault: "3.83.34" is read as 3.8334.
- Printed with a fault: "0.92.31" is read as 0.9231.
- Printed with a fault: "-5,19676916E-13" is read as -5.19676916E-13.
- The table was read by an AI from the text of the patent and traced before it was taken.
