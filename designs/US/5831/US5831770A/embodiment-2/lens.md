# Lithography lens for 248 nm, NA 0.6

- lens: US5831770A/embodiment-2
- source: US5831770A
- example: Second embodiment, Table 3, in text.md
- type: lithography, lenses
- elements: 29
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.6
- wavelength_um: 0.2484
- reading: AI

## Description

A four times reducing lens for wafer steppers and scanners, by Nikon. Light from reticle and to the
wafer runs parallel to the axis (telecentric on both sides). Six groups of lenses, all of fused
silica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 248.4 nm, the wavelength of the patent.

## System

- Object at a distance of 95.002 from surface 1.
- Stop: 15.2 behind surface 38, the middle of the space.
- Numerical aperture at the object 0.15.
- Field: image heights up to 13.2.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 383.8269 | 14.026 | 1.50839 |  |
| 2 | 266.325 | 5.499 | air |  |
| 3 | 382.6191 | 19.919 | 1.50839 |  |
| 4 | -448.3326 | 0.999 | air |  |
| 5 | 317.1354 | 18.251 | 1.50839 |  |
| 6 | -1063.684 | 0.969 | air |  |
| 7 | 219.6658 | 19.484 | 1.50839 |  |
| 8 | -3489.739 | 0.979 | air |  |
| 9 | 153.9521 | 11.008 | 1.50839 |  |
| 10 | 93.7481 | 13.309 | air |  |
| 11 | 172.1542 | 9.389 | 1.50839 |  |
| 12 | 103.2069 | 18.389 | air |  |
| 13 | infinity | 13.231 | 1.50839 |  |
| 14 | 146.4322 | 19.977 | air |  |
| 15 | -247.3179 | 12.939 | 1.50839 |  |
| 16 | 264.888 | 22.517 | air |  |
| 17 | -120.3809 | 12.48 | 1.50839 |  |
| 18 | -1183.926 | 11.055 | air |  |
| 19 | -236.1758 | 16.077 | 1.50839 |  |
| 20 | -155.0974 | 0.828 | air |  |
| 21 | 606.228 | 34.973 | 1.50839 |  |
| 22 | -197.8414 | 0.991 | air |  |
| 23 | 1363.09 | 22.522 | 1.50839 |  |
| 24 | -385.0709 | 0.999 | air |  |
| 25 | 434.6219 | 20.675 | 1.50839 |  |
| 26 | -1613.166 | 1.849 | air |  |
| 27 | 162.2392 | 28.431 | 1.50839 |  |
| 28 | 477.5166 | 1.918 | air |  |
| 29 | 158.6229 | 18.386 | 1.50839 |  |
| 30 | 122.0405 | 14.568 | air |  |
| 31 | 192.4261 | 18.943 | 1.50839 |  |
| 32 | 116.786 | 30.097 | air |  |
| 33 | -180.8044 | 11.565 | 1.50839 |  |
| 34 | 193.6045 | 29.088 | air |  |
| 35 | -117.6017 | 15.478 | 1.50839 |  |
| 36 | infinity | 16.705 | air |  |
| 37 | -281.8313 | 17.538 | 1.50839 |  |
| 38 | -197.0364 | 30.4 | air |  |
| 39 | -1287.112 | 28.427 | 1.50839 |  |
| 40 | -205.2784 | 0.986 | air |  |
| 41 | 1340 | 19.372 | 1.50839 |  |
| 42 | -734.1928 | 0.976 | air |  |
| 43 | 425.9667 | 35.314 | 1.50839 |  |
| 44 | -452.4529 | 11.389 | air |  |
| 45 | -266.5251 | 18.309 | 1.50839 |  |
| 46 | -417.4679 | 1.024 | air |  |
| 47 | 281.1377 | 37.708 | 1.50839 |  |
| 48 | -873.6096 | 0.983 | air |  |
| 49 | 166.9185 | 32.406 | 1.50839 |  |
| 50 | 344.9813 | 1.302 | air |  |
| 51 | 131.2756 | 41.647 | 1.50839 |  |
| 52 | 358.3721 | 9.572 | air |  |
| 53 | 1330.69 | 29.039 | 1.50839 |  |
| 54 | 63.7625 | 24.329 | air |  |
| 55 | 61.9425 | 19.288 | 1.50839 |  |
| 56 | 161.9965 | 5.136 | air |  |
| 57 | 194.7332 | 12.825 | 1.50839 |  |
| 58 | 1025.115 | 18.512 | air |  |

The number in the material column is the index at 248.4 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.25 |  | 0.001 | printed | text |
| na_image | numerical aperture at the image | axis | 0.6 |  | 0.006 | printed | text |
| image | paraxial image behind the last surface of the table |  | 18.512 | mm | 0.074 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that it is between the two meniscus lenses L51 and L52, not where.
- Aperture: the numerical aperture 0.6 at the image is printed. The one at the object is this times
  the magnification.
- Field: the patent gives 26.4 mm, the diameter of the exposure area or the diagonal of the slit.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.04 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
