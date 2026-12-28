# Zoom lens, 12 elements, 36.25 to 87.01 mm, f/4.1 to 6.2

- lens: US7933072B2/example-1
- source: US7933072B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.25 to 87.01
- f_number: 4.1 to 6.2
- half_field_deg: 41.3 to 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and one aspheric surface. The focal length is 36.25 to 87.01 mm at f/4.1 to 6.2, with a
half field of 41.3 to 19.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.25 | 4.1 | 41.3 | 10.38 | 51.04 | 9.19 | 60.2 |
| 2 | 65.26 | 5 | 25.2 | 14.49 | 12.12 | 3.72 | 91.71 |
| 3 | 87.01 | 6.2 | 19.4 | 10.13 | 1.6 | 2.63 | 113.7 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.609 | 3.5 | 1.72916 / 54.7 | element 1 |
| 2 | 31.787 | 15.45 | air |  |
| 3 | infinity | 2.04 | 1.5176 / 63.5 | element 2 |
| 4 | 35.019 | 7.68 | air | asphere |
| 5 | 67.431 | 9.9 | 1.883 / 40.8 | element 3 |
| 6 | -163.829 | d6 | air |  |
| 7 | -100.05 | 1.66 | 1.6968 / 55.5 | element 4 |
| 8 | infinity | d8 | air |  |
| 9 | 36.035 | 11.3 | 1.48749 / 70.2 | element 5 |
| 10 | -41.022 | 1.39 | 1.834 / 37.3 | element 6 |
| 11 | 44.105 | 9.13 | 1.71736 / 29.5 | element 7 |
| 12 | -149.464 | 1.98 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 53.604 | 3.95 | 1.48749 / 70.2 | element 8 |
| 15 | -144.409 | 0.16 | air |  |
| 16 | 30.802 | 2.39 | 1.883 / 40.8 | element 9 |
| 17 | 20.34 | 1.12 | air |  |
| 18 | 20.444 | 16.42 | 1.497 / 81.6 | element 10 |
| 19 | -34.548 | 1 | 1.788 / 47.4 | element 11 |
| 20 | 34.548 | 1.88 | air |  |
| 21 | -311.842 | 2 | 1.90366 / 31.3 | element 12 |
| 22 | -60.125 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.00020237667 | -7.8941048E-06 | 3.4238341E-06 | -1.0680428E-06 | 7.9338412E-08 | -2.3939406E-09 | 2.4379184E-12 | -2.6013593E-13 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 4 | 2.8743648E-14 | 2.105391E-15 | 6.5510324E-17 | -3.5588453E-21 | -6.8550615E-19 | 4.5405327E-21 | 9.8592767E-22 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 4 | 2.5138858E-23 | -3.2548866E-24 | 7.8715345E-26 | -6.0628925E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.25 | mm | 0.145 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 60.2 | mm | 0.241 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 65.26 | mm | 0.261 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 91.71 | mm | 0.367 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 87.01 | mm | 0.348 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 113.7 | mm | 0.455 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07933072-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
