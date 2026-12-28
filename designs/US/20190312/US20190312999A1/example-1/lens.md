# Zoom lens, 14 elements, 12.468 to 57.781 mm, f/2.92 to 4.12

- lens: US20190312999A1/example-1
- source: US20190312999A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.468 to 57.781
- f_number: 2.92 to 4.12
- half_field_deg: 41.78 to 10.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "IMAGING OPTICAL SYSTEM, AND IMAGING DEVICE AND CAMERA SYSTEM PROVIDED
WITH SAME". It has 14 elements and 8 aspheric surfaces. The focal length is 12.468 to 57.781 mm at
f/2.92 to 4.12, with a half field of 41.78 to 10.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 12.468 | 2.92249 | 41.7785 | 0.5517 | 24.2114 | 2.7529 | 7.7397 | 11.9411 | 1.0253 |
| 2 | 26.8405 | 3.63149 | 21.8341 | 13.9307 | 7.1726 | 3.6118 | 7.5145 | 22.3695 | 1.0362 |
| 3 | 57.7811 | 4.1199 | 10.5494 | 33.6892 | 0.2 | 2.9434 | 13.9936 | 31.6155 | 0.9462 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.1169 | 1.5 | 1.71736 / 29.5 | element 1 |
| 2 | 76.0759 | 4.195 | 1.59349 / 67 | element 2 |
| 3 | 870.2592 | 0.2 | air |  |
| 4 | 50.7004 | 4.2988 | 1.618 / 63.4 | element 3 |
| 5 | 160.5186 | d5 | air |  |
| 6 | 135.904 | 0.9 | 1.8042 / 46.5 | element 4 |
| 7 | 10.9399 | 4.5386 | air |  |
| 8 | 65.3321 | 2 | 1.80569 / 40.5 | element 5, asphere |
| 9 | 46.6925 | 5.4214 | air | asphere |
| 10 | -12.8828 | 0.75 | 1.59282 / 68.6 | element 6 |
| 11 | -22.4882 | 0.2 | air |  |
| 12 | 45835.441 | 2.0413 | 1.92286 / 20.9 | element 7 |
| 13 | -47.0583 | d13 | air |  |
| 14 | infinity | 2.3 | air | stop |
| 15 | 21.3117 | 3.7208 | 1.68823 / 31.1 | element 8, asphere |
| 16 | 68.9966 | 3.2622 | air | asphere |
| 17 | 22.9564 | 4.2 | 1.60801 / 46.2 | element 9 |
| 18 | -38.4734 | 0.5 | air |  |
| 19 | 198.7881 | 0.7 | 2.001 / 29.1 | element 10 |
| 20 | 11.3508 | 4.9093 | 1.497 / 81.6 | element 11 |
| 21 | -80.5918 | 0.4 | air |  |
| 22 | 28.6673 | 3.0283 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -55.7409 | d23 | air | asphere |
| 24 | 90.8791 | 1 | 1.80569 / 40.5 | element 13, asphere |
| 25 | 19.3505 | d25 | air | asphere |
| 26 | 28.7855 | 1.7458 | 1.92286 / 20.9 | element 14 |
| 27 | 46.7611 | d27 | air |  |
| 28 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 8 | -3.53047 | 6.22293E-05 | 2.9986E-07 | -8.88228E-09 | 2.3326E-10 | -2.4211E-12 | 1.08796E-14 |
| 9 | 0 | 1.94271E-05 | -1.64209E-07 | 1.65145E-09 | -7.38961E-12 | 0 | 0 |
| 15 | 0 | -2.67495E-05 | -4.32483E-07 | 2.73657E-09 | -1.48711E-10 | 1.84758E-12 | -8.18122E-15 |
| 16 | 0 | 1.05076E-06 | -4.17305E-07 | -1.42321E-09 | -2.80039E-11 | 3.65868E-13 | -3.35745E-16 |
| 22 | 4.53865 | -4.16794E-05 | -9.8924E-07 | 8.02776E-09 | -2.75765E-10 | 1.40896E-12 | 0 |
| 23 | 0 | -6.8201E-06 | -1.14308E-06 | 1.27628E-08 | -2.59262E-10 | 1.03955E-12 | 0 |
| 24 | 0 | 7.88246E-05 | -2.82183E-06 | 5.80673E-08 | -5.12763E-10 | 0 | 0 |
| 25 | 0 | 7.98435E-05 | -2.79673E-06 | 5.68685E-08 | -5.36803E-10 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.468 | mm | 0.0499 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 26.8405 | mm | 0.107 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 57.7811 | mm | 0.231 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20190312999_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
