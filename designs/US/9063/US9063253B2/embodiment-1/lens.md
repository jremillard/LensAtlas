# Zoom lens, 14 elements, 92.74 to 64.66 mm

- lens: US9063253B2/embodiment-1
- source: US9063253B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 92.74 to 64.66
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Imaging lens". It has 14 elements with spherical
surfaces only. The focal length is 92.74 to 64.66 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d13 | d14 | d16 | d19 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 92.74 | not given | not given | 1.2 | 20.05 | 14 | 6.7201 | 1.7996 | 47.0332 |
| 2 | 81.62 | not given | not given | 9.8415 | 11.4085 | 9.2987 | 1.0992 | 12.1217 | 6.373 |
| 3 | 64.66 | not given | not given | 19.2488 | 2.0012 | 1.7 | 1.4506 | 19.369 | -18.2344 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.1724 | 4.7932 | 1.7725 / 49.6 | element 1 |
| 2 | -134.3107 | 0.15 | air |  |
| 3 | 63.0015 | 7.5198 | 1.437 / 95.1 | element 2 |
| 4 | -90.2962 | 1.192 | 1.84666 / 23.78 | element 3 |
| 5 | 1612.2365 | 0.15 | air |  |
| 6 | 41.7672 | 4.6981 | 1.437 / 95.1 | element 4 |
| 7 | 305.1013 | d7 | air |  |
| 8 | 192.1 | 1.2 | 1.816 / 46.62 | element 5 |
| 9 | 33.512 | 4.912 | air |  |
| 10 | -46.9417 | 1 | 1.48749 / 70.24 | element 6 |
| 11 | 39.8523 | 3.3499 | air |  |
| 12 | 60.8772 | 3.1 | 1.84666 / 23.78 | element 7 |
| 13 | -1857.925 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 344.475 | 3.005 | 1.59282 / 68.62 | element 8 |
| 16 | -85.8423 | d16 | air |  |
| 17 | 110.2146 | 0.9 | 1.72825 / 28.46 | element 9 |
| 18 | 30.5835 | 6.423 | 1.6779 / 55.35 | element 10 |
| 19 | -90.2521 | d19 | air |  |
| 20 | 541.4261 | 0.8952 | 1.58913 / 61.13 | element 11 |
| 21 | 23.2442 | 2.7112 | 1.80518 / 25.42 | element 12 |
| 22 | 31.7632 | 10.1125 | air |  |
| 23 | 42.0889 | 4.9125 | 1.72 / 50.23 | element 13 |
| 24 | -136.0043 | 6.0015 | air |  |
| 25 | -67.7129 | 1.2 | 1.84666 / 23.78 | element 14 |
| 26 | 131.5116 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 92.74 | mm | 0.371 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 81.62 | mm | 0.326 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 64.66 | mm | 0.259 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US009063253_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- **Doubtful values:** the table gives other values than these: `f_3` (calculated 64.9771). A number
  in the table or the printed value may be misprinted, or it is rounded differently.
