# Projection zoom lens with an image inside, 22 elements, 5.03 to 5.53 mm, f/1.99

- lens: US10247927B2/example-5
- source: US10247927B2
- example: Example 5, in text.md
- type: projection lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.03 to 5.53
- f_number: 1.99
- half_field_deg: 70.8 to 69
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Zoom lens, projection
display device, and imaging apparatus". It has 22 elements with 6 aspheric surfaces. The focal
length is 5.03 to 5.53 mm at f/1.99, with a half field of 70.8 to 69 degrees. The table gives 2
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

| position | focal length | F-number | half field (deg) | d24 | d27 | d29 | d38 | d42 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.03 | 1.99 | 70.8 | 83.73 | 8.06 | 34.69 | 11.2 | 5.02064 |
| 2 | 5.53 | 1.99 | 69 | 82.73 | 1.03 | 39.01 | 14.91 | 5.01244 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.2884 | 3.6011 | 1.491 / 57.58 | asphere |
| 2 | -155.3057 | 3.3263 | air | asphere |
| 3 | 74.6884 | 2.9009 | 1.7645 / 49.10 |  |
| 4 | 34.6082 | 11.0325 | air |  |
| 5 | 97.0443 | 2.1007 | 1.834 / 37.16 |  |
| 6 | 24.2838 | 11.8281 | air |  |
| 7 | -1215.4088 | 1.6 | 1.762 / 40.10 |  |
| 8 | 33.0191 | 10.6076 | air |  |
| 9 | 80.5414 | 4.1216 | 1.491 / 57.58 | asphere |
| 10 | 62.4747 | 8.5693 | air | asphere |
| 11 | 710.6298 | 9.7672 | 1.74077 / 27.76 |  |
| 12 | -109.043 | 1.0008 | air |  |
| 13 | 640.2342 | 6.8966 | 1.72047 / 34.71 |  |
| 14 | -55.7008 | 51.8063 | air |  |
| 15 | 51.0008 | 8.586 | 1.53775 / 74.70 |  |
| 16 | -60.4841 | 2.4114 | air |  |
| 17 | 68.4386 | 12.8165 | 1.55352 / 71.72 |  |
| 18 | -29.756 | 1.7552 | 1.80518 / 25.42 |  |
| 19 | 23.8559 | 10.4663 | 1.497 / 81.54 |  |
| 20 | -76.555 | 12.4259 | air |  |
| 21 | -58.2522 | 5.4379 | 1.491 / 57.58 | asphere |
| 22 | -42.9387 | 2.5668 | air | asphere |
| 23 | 80.9403 | 8.1645 | 1.84666 / 23.78 |  |
| 24 | -103.9712 | d24 | air |  |
| 25 | -152.2506 | 2.1518 | 1.80518 / 25.42 |  |
| 26 | 100.8349 | 15.6143 | 1.58144 / 40.89 |  |
| 27 | -51.5599 | d27 | air |  |
| 28 | 88.1919 | 8.4662 | 1.79952 / 42.22 |  |
| 29 | -210.2631 | d29 | air |  |
| 30 | 25.1055 | 4.5137 | 1.83481 / 42.72 |  |
| 31 | 96.7719 | 0.7733 | air |  |
| 32 | 136.6727 | 1.7421 | 1.74 / 28.30 |  |
| 33 | 17.9608 | 9.8264 | air |  |
| 34 | -21.3255 | 1.2133 | 1.84666 / 23.78 |  |
| 35 | 105.706 | 9.753 | 1.53775 / 74.70 |  |
| 36 | -28.7597 | 2.9745 | air |  |
| 37 | 207.9254 | 6.4159 | 1.53775 / 74.70 |  |
| 38 | -35.6901 | d38 | air |  |
| 39 | 70.9045 | 5.378 | 1.89286 / 20.36 |  |
| 40 | -295.0634 | 16 | air |  |
| 41 | infinity | 25 | 1.51633 / 64.14 | plane plate |
| 42 | infinity | d42 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.2734761 | 5.1985187E-04 | 1.9763284E-05 | -1.6305565E-06 | 3.0348839E-08 | 5.6305883E-10 | -3.1108009E-11 | 1.7790065E-13 | 1.3532123E-14 | -2.5759774E-16 | -1.6410557E-18 | 8.3622557E-20 | -3.5608932E-22 | -8.9313018E-24 | 7.8602762E-26 | 0 |
| 2 | -8.3360927 | 9.0335021E-04 | -1.6525091E-04 | 3.4303311E-05 | -4.8667707E-06 | 4.7974067E-07 | -3.3617036E-08 | 1.7071769E-09 | -6.3573147E-11 | 1.7374002E-12 | -3.443918E-14 | 4.815521E-16 | -4.5008505E-18 | 2.5224419E-20 | -6.4082871E-23 | 0 |
| 9 | 0 | 0 | -5.506223E-05 | 1.5439444E-06 | 2.7013108E-07 | -2.1089786E-08 | -3.824218E-10 | 7.8171041E-11 | -9.9972509E-13 | -9.253888E-14 | 2.4215307E-15 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | -2.3394386E-20 | -4.3592243E-05 | 2.1318397E-06 | 1.2475666E-07 | -1.5925957E-08 | 8.0403955E-11 | 4.2551823E-11 | -9.9859665E-13 | -3.8563402E-14 | 1.2366715E-15 | 0 | 0 | 0 | 0 | 0 |
| 21 | 0 | 6.2076349E-20 | 4.6376492E-05 | -2.8424503E-06 | -2.9868101E-07 | 2.7173987E-08 | 7.1065212E-10 | -1.3454636E-10 | 1.1031082E-13 | 3.7863369E-13 | -5.1328606E-15 | -6.287876E-16 | 1.155717E-17 | 5.8558295E-19 | -7.9407407E-21 | -2.3636099E-22 |
| 22 | 0 | -1.2588447E-19 | 8.1376411E-05 | -3.9160856E-06 | -2.2716575E-07 | 2.3037679E-08 | 2.3051617E-10 | -6.5025147E-11 | 1.3687379E-13 | 1.0996107E-13 | -6.6708372E-16 | -1.098306E-16 | 8.0627956E-19 | 5.9172521E-20 | -3.485125E-22 | -1.317465E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.03 | mm | 0.0201 | printed | Table 13 |
| f_2 | focal length | position 2 | 5.53 | mm | 0.0221 | printed | Table 13 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- Stop: the text says that the display side is telecentric. A ray that is parallel to the axis there
  crosses the axis near this surface at the first position.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- The table was read by an AI from the text of the patent and traced before it was taken.
