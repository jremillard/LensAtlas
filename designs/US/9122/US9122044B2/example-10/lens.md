# Zoom lens, 12 elements, 16.52 to 48.66 mm, f/3.59 to 5.62

- lens: US9122044B2/example-10
- source: US9122044B2
- example: Example 10, TABLE-US-00028 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.52 to 48.66
- f_number: 3.59 to 5.62
- half_field_deg: 44.7 to 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Zoom lens and imaging apparatus". It has 12
elements and 6 aspheric surfaces. The focal length is 16.52 to 48.66 mm at f/3.59 to 5.62, with a
half field of 44.7 to 16.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d21 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 16.52 | 3.59 | 44.7 | 0.7 | 14.56 | 2.2 | 2.395839 |
| 2 | 28.03 | 4.54 | 27.4 | 8.54 | 7.73 | 13.36 | 2.393284 |
| 3 | 48.66 | 5.62 | 16.1 | 22.04 | 3.43 | 24.95 | 2.374278 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.7584 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 35.396 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 172.509 | d3 | air |  |
| 4 | 45.6995 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 10.3829 | 6.2 | air |  |
| 6 | -79.1957 | 1.05 | 1.58063 / 59.15 | element 4, asphere |
| 7 | 24.5916 | 0.13 | air | asphere |
| 8 | 18.6905 | 2.5 | 1.94595 / 17.98 | element 5 |
| 9 | 42.1169 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 21.8562 | 2.67 | 1.80348 / 40.44 | element 6, asphere |
| 12 | -89.2045 | 1.87 | air | asphere |
| 13 | infinity | 0.71 | 1.8 / 29.84 | element 7 |
| 14 | 13.4916 | 4.79 | 1.497 / 81.54 | element 8 |
| 15 | -13.4916 | 2.51 | air |  |
| 16 | -65.5278 | 1 | 1.58063 / 59.15 | element 9, asphere |
| 17 | 43.5543 | 5.2 | air | asphere |
| 18 | 52.6806 | 3.1 | 1.618 / 63.33 | element 10 |
| 19 | -29.4392 | 3.6 | air |  |
| 20 | -18.0675 | 0.8 | 1.53172 / 48.84 | element 11 |
| 21 | infinity | d21 | air |  |
| 22 | infinity | 2.8 | 1.71299 / 53.87 | element 12 |
| 23 | -60.062 | 11.95 | air |  |
| 24 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 1.3261466E-04 | -5.4682543E-04 | 1.3565342E-04 | -1.4185107E-05 | 9.5421085E-08 | 5.9631616E-08 | 3.1386593E-09 |
| 7 | 0 | -3.253596E-04 | -2.5379984E-04 | 4.8091827E-05 | -9.3857983E-07 | -6.6624311E-07 | 9.8143733E-09 | 8.359964E-09 |
| 11 | 0 | 2.6294284E-05 | -1.163771E-04 | 3.9422076E-05 | -8.9945096E-06 | -1.9079783E-06 | 9.1846164E-07 | -1.0148435E-07 |
| 12 | 0 | 1.9526224E-05 | 3.7582449E-05 | -5.7284888E-05 | 2.745855E-05 | -5.8809212E-06 | 2.6764805E-07 | -6.842107E-09 |
| 16 | 0 | -1.8360679E-04 | 1.9368904E-04 | -3.5237961E-05 | 2.0859307E-06 | 6.4568744E-07 | 4.9544239E-08 | -7.8058311E-09 |
| 17 | 0 | 2.5717863E-06 | 1.2010679E-04 | -1.5429248E-05 | 9.5831263E-07 | 3.8362823E-08 | 2.3179864E-08 | 5.7935754E-09 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -1.3822195E-10 | -3.4107461E-11 | -3.4036975E-12 | -1.2451233E-13 | 4.847138E-15 | 1.7134692E-15 | 2.5051251E-16 |
| 7 | 6.4321867E-10 | -2.7310772E-11 | -1.1959289E-11 | -1.4007516E-12 | -3.9869227E-14 | 9.8853248E-15 | 2.1174214E-15 |
| 11 | 3.0613861E-09 | -8.9251715E-10 | 1.5660735E-11 | 2.7910491E-11 | 2.3779804E-12 | -6.1234031E-13 | -1.0624393E-13 |
| 12 | 1.9828373E-08 | -3.2761969E-10 | -5.0392516E-10 | -7.4083489E-11 | 6.929351E-12 | 6.0015653E-12 | -8.0969893E-13 |
| 16 | -2.988746E-09 | -4.4086247E-10 | -1.6646737E-11 | 9.5996E-12 | 3.1905268E-12 | 5.4270137E-13 | 4.1092155E-14 |
| 17 | 7.3191964E-10 | -1.990219E-11 | -3.5193428E-11 | -9.9287205E-12 | -1.7170673E-12 | -1.3544163E-13 | 2.7232681E-14 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | 1.1358833E-18 | 4.3278274E-18 | 2.4800382E-19 | -7.3205718E-20 |
| 7 | 1.7756233E-16 | -3.9729409E-18 | -2.1787272E-18 | -3.7402136E-20 |
| 11 | -1.1791378E-14 | 2.6975712E-15 | 1.1329425E-15 | -1.2948261E-16 |
| 12 | -1.6735466E-14 | -4.3695473E-16 | 1.4359945E-15 | -8.1457656E-17 |
| 16 | -8.1318557E-15 | -4.0481586E-15 | -6.7263597E-16 | 1.1996698E-16 |
| 17 | 1.5276751E-14 | 3.5691419E-15 | 2.8689331E-16 | -1.6672489E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.52 | mm | 0.0661 | printed | TABLE-US-00028 or the text next to it |
| f_2 | focal length | position 2 | 28.03 | mm | 0.112 | printed | TABLE-US-00028 or the text next to it |
| f_3 | focal length | position 3 | 48.66 | mm | 0.195 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
