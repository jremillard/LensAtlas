# Zoom lens, 17 elements, 16.492 to 53.436 mm, f/2.88 to 2.89

- lens: US20160154221A1/example-1
- source: US20160154221A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.492 to 53.436
- f_number: 2.88 to 2.89
- half_field_deg: 43.5 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "ZOOM LENS AND IMAGING APPARATUS". It has 17
elements and 6 aspheric surfaces. The focal length is 16.492 to 53.436 mm at f/2.88 to 2.89, with a
half field of 43.5 to 14.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 16.492 | 2.88 | 43.5 | 0.8 | 19.89 | 2 | 2.6 |
| 2 | 31.059 | 2.74 | 24.3 | 12.276 | 5.636 | 6.395 | 7.25 |
| 3 | 53.436 | 2.89 | 14.4 | 26.783 | 0.685 | 7.257 | 14.396 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.20982 | 2.21 | 1.84666 / 23.78 | element 1 |
| 2 | 54.352 | 6 | 1.618 / 63.33 | element 2 |
| 3 | 139.31177 | 0.1 | air |  |
| 4 | 53.19269 | 6.34 | 1.755 / 52.32 | element 3 |
| 5 | 200.56627 | d5 | air |  |
| 6 | 141.91654 | 1.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 13.47772 | 8.57 | air | asphere |
| 8 | -32.15762 | 1.01 | 1.6968 / 55.53 | element 5 |
| 9 | 17.989 | 7.5 | 1.90366 / 31.31 | element 6 |
| 10 | -39.71555 | 1.38 | air |  |
| 11 | -21.64392 | 1 | 1.72916 / 54.68 | element 7 |
| 12 | -56.68875 | d12 | air |  |
| 13 | 27.66531 | 4 | 1.68458 / 30.88 | element 8, asphere |
| 14 | -787.32682 | 2 | air | asphere |
| 15 | infinity | 3.44 | air | stop |
| 16 | 35.85993 | 1.01 | 1.84666 / 23.78 | element 9 |
| 17 | 15.925 | 6.28 | 1.53775 / 74.7 | element 10 |
| 18 | -48.19335 | 0.5 | air |  |
| 19 | 396.51587 | 3.51 | 1.497 / 81.54 | element 11 |
| 20 | -39.578 | 0.8 | 1.79952 / 42.22 | element 12 |
| 21 | 31.95551 | 1.81 | air |  |
| 22 | 20.62352 | 5.76 | 1.61882 / 63.58 | element 13, asphere |
| 23 | -26.89463 | d23 | air | asphere |
| 24 | infinity | 0.8 | 1.618 / 63.33 | element 14 |
| 25 | 22.13057 | 2.05 | air |  |
| 26 | infinity | 0.81 | 1.84666 / 23.78 | element 15 |
| 27 | 45.984 | 2.54 | 1.497 / 81.54 | element 16 |
| 28 | -121.37904 | d28 | air |  |
| 29 | 310.67587 | 3 | 1.95906 / 17.47 | element 17 |
| 30 | -80.18906 | 19.63 | air |  |
| 31 | infinity | 2.15 | 1.54763 / 54.98 |  |
| 32 | infinity | 0.7 | 1.49784 / 54.98 |  |
| 33 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -2.6826923E-05 | 4.7863658E-06 | -1.8421337E-07 | -1.8337031E-08 | 1.6991972E-09 | 4.0861337E-11 | -7.851143E-12 |
| 7 | -2.3833082 | 5.1722084E-05 | 1.924965E-05 | -4.6557231E-06 | 6.808623E-07 | -4.6108053E-08 | -1.7600435E-09 | 4.557412E-10 |
| 13 | 0 | 4.1332336E-06 | -8.6972277E-06 | 1.5350565E-06 | -7.8404429E-08 | -7.4982002E-09 | 8.8156832E-10 | -9.4816394E-12 |
| 14 | 0 | 1.0143172E-05 | -6.3304378E-06 | 8.2811414E-07 | 1.05711E-08 | -6.8812553E-09 | -2.0359431E-10 | 6.3325383E-11 |
| 22 | 0 | -4.8240511E-05 | 5.2748685E-06 | -6.2154451E-07 | -4.8032329E-08 | 1.3275405E-08 | 6.1331416E-10 | -2.2421975E-10 |
| 23 | 0 | -4.3314253E-07 | 1.6554907E-06 | 5.7603232E-07 | -2.3889843E-07 | 2.0442912E-08 | 2.1682367E-09 | -3.8023797E-10 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -4.307865E-14 | 2.3184894E-14 | 4.1106169E-17 | -4.8125491E-17 | 3.8585298E-19 | 2.7390609E-20 |
| 7 | -5.9515764E-12 | -1.949942E-12 | 1.9031053E-14 | 5.4999737E-15 | 1.9283343E-16 | -2.0233351E-17 |
| 13 | -6.284011E-13 | -2.4248166E-14 | 0 | 0 | 0 | 0 |
| 14 | -3.4680139E-14 | -1.5600198E-13 | 0 | 0 | 0 | 0 |
| 22 | -3.4333485E-12 | 2.2269472E-12 | 2.2654836E-14 | -1.4106854E-14 | -1.194908E-16 | 4.6802864E-17 |
| 23 | -5.6322606E-12 | 2.8361883E-12 | 9.7304729E-15 | -1.094833E-14 | -5.6980089E-16 | 6.3788931E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.492 | mm | 0.066 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.513 | mm | 0.00825 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 31.059 | mm | 0.124 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.513 | mm | 0.0155 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 53.436 | mm | 0.214 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.513 | mm | 0.0267 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20160154221_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
