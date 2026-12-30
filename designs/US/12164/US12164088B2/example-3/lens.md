# Projection lens with an image inside, 23 elements, 4.63 mm, f/2.4

- lens: US12164088B2/example-3
- source: US12164088B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 4.63
- f_number: 2.4
- half_field_deg: 76.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Projection lens and projection
apparatus". It has 23 elements with 4 aspheric surfaces. The focal length is 4.63 mm at f/2.4, with
a half field of 76.3 degrees.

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
- Half field: 76.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.9825 | 2.0009 | 1.804 / 46.53 |  |
| 2 | 25.3271 | 3.3407 | air |  |
| 3 | infinity | 2.0006 | 1.58313 / 59.46 | asphere |
| 4 | 25 | 7.6119 | air | asphere |
| 5 | 75.1586 | 1.2 | 1.84666 / 23.78 |  |
| 6 | 26.9129 | 0.2213 | air |  |
| 7 | 27.2973 | 1.1 | 1.7725 / 49.60 |  |
| 8 | 11.5746 | 13.345 | air |  |
| 9 | -15.7967 | 1.8 | 1.48749 / 70.44 |  |
| 10 | -44.0599 | 1.7929 | air |  |
| 11 | -16.5497 | 5.5231 | 1.51742 / 52.43 |  |
| 12 | -20.1064 | 2.2618 | air |  |
| 13 | 177.4785 | 8.5997 | 1.8061 / 33.27 |  |
| 14 | -57.1584 | 2.3453 | air |  |
| 15 | 95.4359 | 3.3138 | 1.744 / 44.79 |  |
| 16 | -91.91 | 36.6303 | air |  |
| 17 | 36.2811 | 13.4099 | 1.497 / 81.54 |  |
| 18 | -25.658 | 1.3015 | 1.84666 / 23.78 |  |
| 19 | 75.904 | 0.1008 | air |  |
| 20 | 39.7176 | 1.2923 | 1.84666 / 23.78 |  |
| 21 | 30.1575 | 17.0096 | 1.497 / 81.54 |  |
| 22 | -34.9515 | 10.9385 | air |  |
| 23 | -38.1062 | 3.1385 | 1.58313 / 59.46 | asphere |
| 24 | -30.3405 | 9.9877 | air | asphere |
| 25 | 70.3481 | 9.0774 | 1.80518 / 25.45 |  |
| 26 | -162.2828 | 97.7884 | air |  |
| 27 | 48.794 | 1.5 | 1.84666 / 23.78 |  |
| 28 | 26.904 | 7.5438 | 1.801 / 34.97 |  |
| 29 | -818.5433 | 20.212 | air |  |
| 30 | 117.9005 | 0.9231 | 1.84666 / 23.78 |  |
| 31 | 21.8785 | 7.2051 | 1.5168 / 64.20 |  |
| 32 | -171.1285 | 3.5742 | air |  |
| 33 | 61.9459 | 2.4947 | 1.80518 / 25.46 |  |
| 34 | -388.0297 | 0.0007 | air |  |
| 35 | infinity | 12.271 | air | stop |
| 36 | -25.7001 | 0.9231 | 1.7725 / 49.60 |  |
| 37 | 28.8838 | 5.5253 | 1.497 / 81.54 |  |
| 38 | -31.2485 | 8.4526 | air |  |
| 39 | 160.1808 | 7.0374 | 1.497 / 81.54 |  |
| 40 | -28.1027 | 2 | air |  |
| 41 | 99.1904 | 3.3267 | 1.84666 / 23.78 |  |
| 42 | -273.4027 | 12.7117 | air |  |
| 43 | infinity | 26.05 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.730941E-03 | -4.75975059E-04 | 2.81661393E-05 | 3.25427295E-06 | -4.96719965E-07 | 1.4855809E-08 | 1.34106298E-09 | -1.26380763E-10 | 1.66762058E-12 | 2.93920926E-13 | -1.45815817E-14 | -1.88387252E-16 | 2.86889896E-17 | -2.67383556E-19 | -2.48016874E-20 | 4.68100944E-22 | 8.19324225E-24 | -1.99048598E-25 |
| 4 | -1.343417732 | 3.17823471E-03 | -6.16806895E-04 | 4.40221698E-05 | 1.75772294E-06 | -2.23465322E-07 | -6.07012591E-09 | 9.71509954E-10 | -1.06669048E-11 | -1.90180482E-12 | 6.79984851E-14 | 1.94513933E-15 | -1.23499827E-16 | -9.77315587E-19 | 1.10857684E-19 | 1.20088014E-22 | -4.88768786E-23 | 4.32717514E-26 | 8.34624807E-27 |
| 23 | -1.056307256 | 0 | 1.24330043E-04 | -2.1044282E-05 | 2.37813997E-06 | 1.34616481E-08 | -2.13485866E-08 | 6.6222884E-10 | 7.52235606E-11 | -4.06672276E-12 | -6.27801166E-14 | 6.6472257E-15 | -1.52145565E-16 | 6.31455501E-18 | 1.70725501E-19 | -2.6592152E-20 | 2.94005076E-22 | 1.90185395E-23 | -3.65849713E-25 |
| 24 | -2.09389829 | 0 | 1.25368921E-04 | -1.45906588E-05 | 7.41898309E-07 | 1.87043697E-07 | -1.80709804E-08 | -1.04828992E-09 | 1.34720385E-10 | 2.10073064E-12 | -4.91971866E-13 | 6.32881199E-16 | 1.0070829E-15 | -8.81384616E-18 | -1.18833235E-18 | 1.28948504E-20 | 7.58032945E-22 | -6.2969007E-24 | -2.01868555E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length (absolute value) |  | 4.63 | mm | 0.0185 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Printed with a fault: "-L06669048E-11^" is read as -1.06669048E-11.
- Printed with a fault: "2.3.78" is read as 23.78.
- Printed with a fault: "0.92.31" is read as 0.9231.
- Printed with a fault: "0.22.13" is read as 0.2213.
- Printed with a fault: "2.2.618" is read as 2.2618.
- Printed with a fault: "7.54.38" is read as 7.5438.
- The table was read by an AI from the text of the patent and traced before it was taken.
