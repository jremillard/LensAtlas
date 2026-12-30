# Projection lens with an image inside, 17 elements, 5.27 mm, f/1.8

- lens: US10754238B2/example-6
- source: US10754238B2
- example: Example 6, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.27
- f_number: 1.8
- half_field_deg: 66.1
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 17 elements with 6 aspheric surfaces. The
focal length is 5.27 mm at f/1.8, with a half field of 66.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.764 behind surface 25, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.2918 | 5 | 1.53158 / 55.08 | asphere |
| 2 | -1637.7166 | 15.5147 | air | asphere |
| 3 | 80.126 | 3.8139 | 1.58913 / 61.13 |  |
| 4 | 30.291 | 4.9436 | air |  |
| 5 | 43.4922 | 2.1225 | 1.8919 / 37.13 |  |
| 6 | 23.9833 | 7.0501 | air |  |
| 7 | 70.9595 | 1.7361 | 1.71299 / 53.87 |  |
| 8 | 18.2324 | 8.6885 | air |  |
| 9 | 29.8905 | 3.6571 | 1.58573 / 59.70 | asphere |
| 10 | 27.8914 | 22.0721 | air | asphere |
| 11 | 48.9527 | 14.0009 | 1.804 / 46.58 |  |
| 12 | -32.492 | 2 | 1.80518 / 25.46 |  |
| 13 | -78.5978 | 18.2768 | air |  |
| 14 | 51.8603 | 11.1025 | 1.497 / 81.54 |  |
| 15 | -23.0827 | 1.5448 | 1.84666 / 23.78 |  |
| 16 | -52.9491 | 22.7616 | air |  |
| 17 | -44.7718 | 4.4646 | 1.6935 / 53.18 | asphere |
| 18 | -24.1589 | 67.6529 | air | asphere |
| 19 | -145.1718 | 12.2753 | 1.7725 / 49.60 |  |
| 20 | -60.9882 | 35 | air |  |
| 21 | infinity | 45.3061 | air |  |
| 22 | 99.0531 | 8.1994 | 1.8515 / 40.78 |  |
| 23 | -1021.2325 | 50.0007 | air |  |
| 24 | infinity | 20 | air |  |
| 25 | 20.4083 | 4.0009 | 1.51742 / 52.43 |  |
| 26 | 16.3473 | 1.3149 | air |  |
| 27 | infinity | 4.7448 | air |  |
| 28 | -18.4222 | 2.9997 | 1.85478 / 24.80 |  |
| 29 | 286.8492 | 0.3251 | air |  |
| 30 | -869.1801 | 6.8914 | 1.497 / 81.54 |  |
| 31 | -21.8714 | 0.1991 | air |  |
| 32 | 76.5399 | 9.247 | 1.497 / 81.54 |  |
| 33 | -32.1345 | 25.6477 | air |  |
| 34 | 42.018 | 7.4614 | 1.84666 / 23.78 |  |
| 35 | 155.0228 | 16.8547 | air |  |
| 36 | infinity | 26 | 1.51633 / 64.14 | plane plate |
| 37 | infinity | -0.01834048 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.222101481 | 5.7304737453E-04 | -5.6897061273E-06 | -4.0249849923E-07 | 1.4847850208E-08 | -3.1630909563E-11 | -7.1031422861E-12 | 9.7310993336E-14 | 1.446996118E-15 | -3.7877454409E-17 | -3.9438567779E-20 | 6.2092896389E-21 | -2.6260719097E-23 | -3.8434555784E-25 | 2.718439033E-27 |
| 2 | -16.000001648 | 8.5671590755E-04 | -1.0098974063E-04 | 1.5468968386E-05 | -1.7913823233E-06 | 1.4192118279E-07 | -7.9073572376E-09 | 3.188423403E-10 | -9.437946415E-12 | 2.0517742941E-13 | -3.2351206356E-15 | 3.5967469039E-17 | -2.6722208863E-19 | 1.190770997E-21 | -2.4079416426E-24 |
| 9 | 0 | 0 | -4.8932689363E-05 | 0 | 1.1659600714E-08 | 0 | 2.4584736304E-10 | 0 | -3.2048099681E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -4.2703972942E-05 | 0 | 7.6369345203E-09 | 0 | 3.390994365E-10 | 0 | -7.6316904201E-13 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | -16.000006838 | -1.8352703811E-04 | 7.572481006E-05 | -9.3182164264E-06 | 3.243488733E-07 | 3.8965904404E-08 | -4.56172806E-09 | 9.3250995596E-11 | 1.1486173647E-11 | -7.7505816184E-13 | 2.1899750816E-15 | 1.3382691749E-15 | -3.4102018743E-17 | -6.7779022028E-19 | 2.76268833E-20 |
| 18 | -4.358527654 | -2.2740815058E-04 | 8.096899211E-05 | -9.197186133E-06 | 3.9735688741E-07 | 2.682770563E-08 | -4.017178133E-09 | 1.4898900154E-10 | 5.9424137899E-12 | -7.5109893845E-13 | 1.3494742326E-14 | 1.0972162626E-15 | -4.2748739079E-17 | -3.6867006717E-19 | 2.5397005616E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.27 | mm | 0.0211 | printed | Table 16 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent places two flat mirrors in the light path to fold it. They are left out here; the path
  is drawn straight, with the same distances.
- Numbers printed with two decimal points are read as one number: 155.02.28 is 155.0228 and "1
  77250" is 1.77250, as in example 8.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
