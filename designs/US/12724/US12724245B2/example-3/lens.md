# Camera lens, 14 elements, 50.03 mm, f/1.44

- lens: US12724245B2/example-3
- source: US12724245B2
- example: Example 3, in text.md
- type: camera lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.03
- f_number: 1.44
- half_field_deg: 23.39
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from a patent on lenses with thin resin layers. It has 14 elements and 3
aspheric surfaces. The focal length is 50.03 mm at f/1.44, with a half field of 23.39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 50.03 | 1.44 | 23.39 | infinity | 7.5675 | 8.5403 | 1.5 |
| 2 | not given | not given | not given | 2382 | 6.7335 | 8.517 | 2.3576 |
| 3 | not given | not given | not given | 282 | 1 | 8.4611 | 8.1468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.3044 | 1 | 1.59551 / 39.24 | element 1 |
| 2 | 99.3313 | 3.8633 | air |  |
| 3 | -159.2435 | 8.0103 | 1.76385 / 48.49 | element 2 |
| 4 | -30.1079 | 1.2 | 1.77047 / 29.74 | element 3 |
| 5 | 172.6911 | 0.2 | air |  |
| 6 | 60.8144 | 0.15 | 1.58946 / 30.62 | resin, asphere |
| 7 | 65.3234 | 8.1487 | 1.79952 / 42.24 | element 4 |
| 8 | -119.5223 | 0.1 | air |  |
| 9 | -2096.046 | 3.7235 | 1.89286 / 20.36 | element 5 |
| 10 | -121.2291 | d10 | air |  |
| 11 | 43.2649 | 4.2677 | 2.001 / 29.13 | element 6 |
| 12 | 78.6856 | 3.9101 | air |  |
| 13 | infinity | 7.7477 | air |  |
| 14 | -53.858 | 1 | 1.72047 / 34.71 | element 7 |
| 15 | 32.3216 | 5.6097 | 1.43875 / 94.66 | element 8 |
| 16 | 288.2573 | 3.323 | air |  |
| 17 | 41.2838 | 8.3078 | 1.53775 / 74.7 | element 9 |
| 18 | -54.2552 | d18 | air |  |
| 19 | 130.3947 | 0.3 | 1.57844 / 32.31 | resin, asphere |
| 20 | 572.6917 | 5.248 | 1.804 / 46.58 | element 10 |
| 21 | -45.9119 | 1.2 | 1.69895 / 30.13 | element 11 |
| 22 | -2124.8955 | d22 | air |  |
| 23 | -2142.3828 | 6.8998 | 1.90525 / 35.04 | element 12 |
| 24 | -33.7063 | 1.2 | 1.64769 / 33.79 | element 13 |
| 25 | 97.4899 | 5.7826 | air |  |
| 26 | -39.4877 | 1.2 | 1.51823 / 58.9 | element 14, asphere |
| 27 | -620.6618 | 13.5127 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.54852E-06 | 8.52924E-10 | -3.40772E-12 | 6.10886E-15 | -4.28512E-18 |
| 19 | 0 | -8.23122E-06 | -5.74189E-09 | -6.8033E-12 | -1.96932E-14 | 2.97689E-17 |
| 26 | 0 | -5.4238E-06 | 9.92989E-09 | -1.59142E-11 | -1.07744E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.03 | mm | 0.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d11, d19 and d23 of the patent are d10, d18 and d22 here: the list of spaces counts the
  surfaces in another way than the lens table.
- The positions are the settings for a far object and two near ones. The focal lengths at the near
  settings are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
