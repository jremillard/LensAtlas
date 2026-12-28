# Zoom lens, 21 elements, 81.594 to 392.002 mm, f/4.59 to 5.87

- lens: US8503097B2/example-1
- source: US8503097B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.594 to 392.002
- f_number: 4.59 to 5.87
- half_field_deg: 14.88 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Lens system, optical apparatus and manufacturing
method". It has 21 elements and 2 aspheric surfaces. The focal length is 81.594 to 392.002 mm at
f/4.59 to 5.87, with a half field of 14.88 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 28, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d15 | d22 | d28 | d33 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.5935 | 4.59 | 14.885 | 2 | 53.3167 | 2.9663 | 23.1736 | 9.1769 | 54.9998 |
| 2 | 199.3602 | 5.61 | 6.065 | 23.7622 | 23.8139 | 10.7068 | 15.3971 | 7.4489 | 64.5041 |
| 3 | 392.0025 | 5.87 | 3.1 | 28.4231 | 2 | 27.8599 | 2.0146 | 3.0225 | 82.3125 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 131.4316 | 3.3 | 1.79952 / 42.24 | element 1 |
| 2 | 79.5641 | 10.6 | 1.49782 / 82.52 | element 2 |
| 3 | -1117.1906 | 0.1 | air |  |
| 4 | 125.2669 | 3.7 | 1.49782 / 82.52 | element 3 |
| 5 | 226.1411 | 12.7115 | air |  |
| 6 | 97.0031 | 3 | 1.84666 / 23.78 | element 4 |
| 7 | 69.6269 | 10 | 1.58913 / 61.16 | element 5 |
| 8 | 5170.1602 | d8 | air |  |
| 9 | 281.7482 | 2 | 1.816 / 46.62 | element 6 |
| 10 | 55.1616 | 3.8 | air |  |
| 11 | -253.2341 | 2 | 1.755 / 52.32 | element 7 |
| 12 | 33.0485 | 6.65 | 1.8081 / 22.76 | element 8 |
| 13 | -1843.9411 | 1.8 | air |  |
| 14 | -121.8581 | 2 | 1.816 / 46.62 | element 9 |
| 15 | 81.1182 | d15 | air |  |
| 16 | 44.5 | 5.5 | 1.64 / 60.08 | element 10 |
| 17 | -500.983 | 0.2 | air |  |
| 18 | 47.5 | 6.15 | 1.603 / 65.44 | element 11 |
| 19 | -153.9169 | 2 | 1.80518 / 25.42 | element 12 |
| 20 | 52.6835 | 0.5 | air |  |
| 21 | 44.6691 | 4.75 | 1.59201 / 67.02 | element 13, asphere |
| 22 | 351.2823 | d22 | air |  |
| 23 | 229.8851 | 1.8 | 1.757 / 47.82 | element 14 |
| 24 | 19.3839 | 3.95 | 1.79504 / 28.54 | element 15 |
| 25 | 41.9378 | 1.7 | air |  |
| 26 | 306.008 | 2 | 1.755 / 52.32 | element 16 |
| 27 | 93.0447 | 3.3 | air |  |
| 28 | infinity | d28 | air | stop |
| 29 | 40.9184 | 4.75 | 1.59201 / 67.02 | element 17, asphere |
| 30 | -1709.5554 | 1 | air |  |
| 31 | 118.3219 | 5.6 | 1.48749 / 70.23 | element 18 |
| 32 | -25.1824 | 2 | 1.72047 / 34.71 | element 19 |
| 33 | -46.7938 | d33 | air |  |
| 34 | -31.1643 | 1.5 | 1.804 / 46.57 | element 20 |
| 35 | 37.1717 | 4.9 | 1.72825 / 28.46 | element 21 |
| 36 | -115.4294 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 2.3063 | -6.0735E-06 | -5.8617E-09 | 6.7417E-13 | -1.7957E-14 |
| 29 | 4.2049 | -6.7013E-06 | -1.529E-08 | 2.1354E-11 | -2.4026E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.5935 | mm | 0.326 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 54.9998 | mm | 0.22 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 199.3602 | mm | 0.797 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 64.5041 | mm | 0.258 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 392.0025 | mm | 1.57 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.3125 | mm | 0.329 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08503097-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
