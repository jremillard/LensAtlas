# Projection lens with an image inside, 22 elements, 8.14 mm, f/1.89

- lens: US10788645B2/example-1
- source: US10788645B2
- example: Example 1, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.14
- f_number: 1.89
- half_field_deg: 68.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens with an image inside by Fujifilm from the patent "Imaging lens, projection-type
display apparatus, and imaging apparatus". It has 22 elements with 4 aspheric surfaces. The focal
length is 8.14 mm at f/1.89, with a half field of 68.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.43 behind surface 33, calculated.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.4926 | 6.2002 | 1.53158 / 55.08 | asphere |
| 2 | -449.2226 | 15.999 | air | asphere |
| 3 | 121.2137 | 2.5991 | 1.80518 / 25.46 |  |
| 4 | 33.3183 | 11.6117 | air |  |
| 5 | 88.6084 | 1.7991 | 1.59282 / 68.62 |  |
| 6 | 28.5937 | 21.0637 | air |  |
| 7 | -38.669 | 1.451 | 1.497 / 81.61 |  |
| 8 | 219.0232 | 3.0849 | air |  |
| 9 | -162.9056 | 12.4594 | 1.72916 / 54.68 |  |
| 10 | -42.0949 | 6.5365 | air |  |
| 11 | -37.8099 | 3.1931 | 1.59282 / 68.62 |  |
| 12 | -308.0501 | 1.6869 | air |  |
| 13 | 594.1154 | 18.3699 | 1.6516 / 58.55 |  |
| 14 | -53.3711 | 6.0566 | air |  |
| 15 | 124.1465 | 5.4021 | 1.92286 / 20.88 |  |
| 16 | 843.3282 | 73.6239 | air |  |
| 17 | 82.2247 | 12.4292 | 1.48749 / 70.24 |  |
| 18 | -99.0895 | 6.4887 | air |  |
| 19 | -176.3947 | 12.2978 | 1.72916 / 54.68 |  |
| 20 | -35.7816 | 1.6991 | 1.80518 / 25.46 |  |
| 21 | 45.0376 | 23.0093 | 1.497 / 81.61 |  |
| 22 | -50.5098 | 9.5947 | air |  |
| 23 | -45.7771 | 6.799 | 1.58313 / 59.38 | asphere |
| 24 | -37.2443 | 38.4349 | air | asphere |
| 25 | 172.8351 | 13.0008 | 1.80518 / 25.46 |  |
| 26 | -267.5544 | 118.789 | air |  |
| 27 | 15750.0279 | 6.0004 | 1.72151 / 29.23 |  |
| 28 | 64.0753 | 21.1627 | 1.5168 / 64.20 |  |
| 29 | -88.9712 | 15.4128 | air |  |
| 30 | 77.2348 | 12.4498 | 1.6968 / 55.53 |  |
| 31 | -226.8618 | 28.773 | air |  |
| 32 | 36.873 | 0.9954 | 1.68893 / 31.07 |  |
| 33 | 24.5222 | 24.8054 | air |  |
| 34 | -21.3632 | 0.9491 | 1.738 / 32.26 |  |
| 35 | 444.5407 | 0.2 | air |  |
| 36 | 1322.1158 | 8.2991 | 1.59282 / 68.62 |  |
| 37 | -29.8225 | 0.199 | air |  |
| 38 | 682.2252 | 10.4991 | 1.497 / 81.61 |  |
| 39 | -35.7914 | 23.9097 | air |  |
| 40 | 137.6836 | 6.7991 | 1.92286 / 20.88 |  |
| 41 | -192.9054 | 21.269 | air |  |
| 42 | infinity | 42.694 | 1.51633 / 64.14 | plane plate |
| 43 | infinity | 0.3442273 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.5261091 | 1.2033129E-03 | -2.7182578E-05 | -2.4970042E-06 | 1.6184806E-07 | -9.5130258E-10 | -1.5000665E-10 | 3.0304311E-12 | 6.3970435E-14 | -2.3172076E-15 | -8.1214576E-18 | 8.916751E-19 | -3.2130984E-21 | -1.8988201E-22 | 1.4364312E-24 | 2.1405975E-26 | -2.1856781E-28 | -1.0004767E-30 | 1.2239178E-32 |
| 2 | -2.5999956 | 1.5389718E-03 | -7.8378708E-05 | 1.4054005E-06 | -4.7077089E-08 | 4.5030417E-09 | -4.7172479E-11 | -5.4243296E-12 | 7.4885045E-14 | 4.2481517E-15 | -6.6502567E-17 | -1.7728178E-18 | 2.5194051E-20 | 6.0896317E-22 | -9.7268968E-24 | -2.885402E-26 | 1.6969047E-28 | 1.4892222E-29 | -1.0866246E-31 |
| 23 | -2.3409349 | 5.3804722E-05 | 2.4409327E-06 | -4.2475731E-07 | 7.2168147E-08 | -3.6858507E-09 | -1.0647476E-10 | 1.2584491E-11 | -7.3755652E-14 | -1.7188186E-14 | 3.0812973E-16 | 1.2375231E-17 | -3.2719138E-19 | -4.8309791E-21 | 1.7445324E-22 | 9.4770172E-25 | -4.8049001E-26 | -7.1315541E-29 | 5.4427362E-30 |
| 24 | -2.076807 | 3.4650787E-05 | 8.8757471E-06 | -1.3774039E-06 | 1.5892915E-07 | -6.5216503E-09 | -2.0986493E-10 | 2.7278845E-11 | -5.8756713E-13 | -2.8777137E-14 | 1.7753126E-15 | -1.1478835E-17 | -1.70934E-18 | 4.6237369E-20 | 4.9236128E-22 | -3.4310897E-23 | 1.9286105E-25 | 8.5177819E-27 | -1.067772E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.14 | mm | 0.0326 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. The stop is put where a ray that is
  parallel to the axis there crosses the axis.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
