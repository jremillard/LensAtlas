# Camera lens, 12 elements, 78.68 mm, f/1.75

- lens: US20210294073A1/example-1
- source: US20210294073A1
- example: Example 1 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 78.68
- f_number: 1.75
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "IMAGING LENS AND IMAGING APPARATUS". It has
12 elements and 2 aspheric surfaces. The focal length is 78.68 mm at f/1.75, with a half field of 19
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.3255 | 4.66 | 1.79952 / 42.25 | element 1 |
| 2 | 206.9226 | 2.75 | air |  |
| 3 | -420.0742 | 1.68 | 1.72825 / 28.31 | element 2 |
| 4 | 227.5627 | 16.34 | air |  |
| 5 | 41.3284 | 7.02 | 1.755 / 52.34 | element 3 |
| 6 | 285.6388 | 0.2 | air |  |
| 7 | 28.5038 | 8.21 | 1.43875 / 94.66 | element 4 |
| 8 | 329.044 | 1.63 | 1.57099 / 50.8 | element 5 |
| 9 | 17.9857 | 9.8099 | air |  |
| 10 | infinity | 6.0118 | air | stop |
| 11 | -40.9786 | 5.42 | 1.43875 / 94.66 | element 6 |
| 12 | -17.3114 | 1.2 | 1.6727 / 32.18 | element 7 |
| 13 | -62.541 | 6.01 | air |  |
| 14 | -146.6394 | 7.26 | 1.81 / 41 | element 8, asphere |
| 15 | -33.0799 | 2.32 | air | asphere |
| 16 | 145.617 | 8.67 | 1.883 / 39.22 | element 9 |
| 17 | -48.319 | 1.94 | 1.5927 / 35.31 | element 10 |
| 18 | infinity | 2.33 | air |  |
| 19 | -105.4941 | 1.3 | 1.5168 / 64.21 | element 11 |
| 20 | infinity | 2.89 | air |  |
| 21 | -86.5553 | 1.3 | 1.64769 / 33.84 | element 12 |
| 22 | infinity | 20.1247 | air |  |
| 23 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 24 | infinity | 1.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.0088242E-06 | -2.6513493E-07 | 1.7071672E-08 | 8.2564362E-10 | -1.0054449E-12 | -1.7643417E-11 | 6.0868319E-13 |
| 15 | 0 | 1.3965451E-07 | -2.3150181E-07 | 1.5432308E-08 | 4.7477332E-10 | -8.1934546E-11 | -8.2435003E-13 | 1.574072E-13 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 | A17 |
|---|---|---|---|---|---|---|---|
| 14 | 4.7629976E-14 | 1.3561314E-17 | -1.9007385E-16 | 5.4134773E-18 | -6.3292092E-19 | 6.8084206E-21 | 4.8308631E-21 |
| 15 | 1.2547704E-14 | -9.8161787E-16 | -1.6440179E-17 | 3.9921882E-18 | -7.9972791E-20 | -7.0611745E-21 | 1.5944044E-22 |

| surface | A18 | A19 | A20 |
|---|---|---|---|
| 14 | -1.8685654E-22 | -3.6580337E-24 | 1.880646E-25 |
| 15 | 3.8876927E-24 | 5.0171611E-25 | -2.1180317E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 78.68 | mm | 0.315 | printed | the lens table of Example 1 |
| bf | paraxial focus from the last surface of the table |  | 1.05 | mm | 0.0393 | printed | the lens table of Example 1 |
| ih | image height of the chief ray, magnitude | 19.0 deg | 27.35 | mm | 0.547 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20210294073_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
