# Zoom lens, 17 elements, 72.053 to 291.097 mm, f/4.12 to 5.77

- lens: US20210286156A1/example-6
- source: US20210286156A1
- example: Example 6 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.053 to 291.097
- f_number: 4.12 to 5.77
- half_field_deg: 10.8 to 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "ZOOM LENS AND IMAGING APPARATUS". It has 17
elements and 2 aspheric surfaces. The focal length is 72.053 to 291.097 mm at f/4.12 to 5.77, with a
half field of 10.8 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d23 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.053 | 4.12 | 10.8 | 2.108 | 17.824 | 9.041 | 12.554 | 2.978 | 0.99 |
| 2 | 127.769 | 4.9 | 6.2 | 35.699 | 9.81 | 9.39 | 12.205 | 9.994 | 0.96 |
| 3 | 291.097 | 5.77 | 2.8 | 72.334 | 1.87 | 19.307 | 2.288 | 21.689 | 1.75 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 245.94174 | 2 | 1.8061 / 33.27 | element 1 |
| 2 | 100.008 | 6.24 | 1.48749 / 70.42 | element 2 |
| 3 | -278.46212 | 0.15 | air |  |
| 4 | 84.82221 | 4.54 | 1.497 / 81.59 | element 3 |
| 5 | 399.21233 | d5 | air |  |
| 6 | 179.72328 | 2.47 | 1.48749 / 70.42 | element 4 |
| 7 | -179.72328 | 13.056 | air |  |
| 8 | infinity | 1.01 | 1.83481 / 42.74 | element 5 |
| 9 | 18.2954 | 3.09 | 1.89286 / 20.36 | element 6 |
| 10 | 38.00289 | 2.677 | air |  |
| 11 | -31.54978 | 1 | 1.91082 / 35.25 | element 7 |
| 12 | -88.17798 | d12 | air |  |
| 13 | infinity | 0.75 | air | stop |
| 14 | 20.14224 | 4.04 | 1.58313 / 59.38 | element 8, asphere |
| 15 | 100.95599 | 7.084 | air | asphere |
| 16 | 37.52682 | 1 | 1.883 / 39.22 | element 9 |
| 17 | 14.2141 | 5.14 | 1.497 / 81.59 | element 10 |
| 18 | -229.03631 | d18 | air |  |
| 19 | 142.71745 | 2.37 | 1.788 / 47.37 | element 11 |
| 20 | -49.04258 | 0.846 | air |  |
| 21 | -23.6923 | 1.12 | 1.6398 / 34.47 | element 12 |
| 22 | 23.6923 | 3.76 | 1.8707 / 40.73 | element 13 |
| 23 | -46.00978 | d23 | air |  |
| 24 | 71.77426 | 1 | 1.741 / 52.64 | element 14 |
| 25 | 18.58085 | 1.552 | air |  |
| 26 | 399.50103 | 3.76 | 1.64769 / 33.79 | element 15 |
| 27 | -14.6049 | 1.01 | 1.788 / 47.37 | element 16 |
| 28 | infinity | d28 | air |  |
| 29 | -37.23339 | 2.59 | 1.91082 / 35.25 | element 17 |
| 30 | -26.66311 | 26.284 | air |  |
| 31 | infinity | 2.85 | 1.54763 / 54.98 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 14 | 0 | -1.6557317E-06 | -8.7163585E-07 | 2.3497768E-07 | -3.3880102E-08 | 2.0590459E-09 | 7.502495E-12 | -5.2428804E-12 |
| 15 | 0 | 8.5826551E-06 | -1.0801504E-06 | 2.9070569E-07 | -4.305717E-08 | 3.2719258E-09 | -9.0431876E-11 | -2.172509E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.053 | mm | 0.288 | printed | the lens table of Example 6 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.99 | mm | 0.036 | printed | the lens table of Example 6 |
| f_2 | focal length | position 2 | 127.769 | mm | 0.511 | printed | the lens table of Example 6 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.96 | mm | 0.0639 | printed | the lens table of Example 6 |
| f_3 | focal length | position 3 | 291.097 | mm | 1.16 | printed | the lens table of Example 6 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.75 | mm | 0.146 | printed | the lens table of Example 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20210286156_Example06P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `bf_1` (calculated 1.12269), `bf_2`
  (calculated 1.12092), `bf_3` (calculated 1.12303). A number in the table or the printed value may
  be misprinted, or it is rounded differently.
