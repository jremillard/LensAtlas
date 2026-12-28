# Camera lens, 14 elements, 60.09 mm, f/2.88

- lens: US8493664B2/example-6
- source: US8493664B2
- example: Example 6 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.09
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Close-up lens, imaging apparatus, and method for
focusing close-up lens". It has 14 elements with spherical surfaces only. The focal length is 60.09
mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: in the space behind surface 13. The lens table prints only the whole space. The Zemax file has the
  stop 12.82 behind surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.6392 | 2 | 1.883 | element 1 |
| 2 | 24.1735 | 4.5 | air |  |
| 3 | 107.0994 | 3.2 | 1.83481 | element 2 |
| 4 | -118.9379 | 0.1 | air |  |
| 5 | 23.9586 | 2.2 | 1.48749 | element 3 |
| 6 | 22.1799 | 1.7 | air |  |
| 7 | 43.401 | 3.5 | 1.56384 | element 4 |
| 8 | -804.1163 | 3.53723 | air |  |
| 9 | -81.7637 | 1.6 | 1.883 | element 5 |
| 10 | 49.2732 | 3.4322 | air |  |
| 11 | -35.4331 | 2.1 | 1.72 / 12 | element 6 |
| 12 | 32.3118 | 8 | 1.883 / 13 | element 7 |
| 13 | -30.39 | 34.47 | air |  |
| 14 | 69.6837 | 4.5 | 1.497 / 16 | element 8 |
| 15 | -45.6572 | 0.1 | air |  |
| 16 | 63.7316 | 5.3 | 1.48749 / 18 | element 9 |
| 17 | -33.6688 | 1.6 | 1.84666 / 19 | element 10 |
| 18 | -91.3448 | 3.17811 | air |  |
| 19 | 661.9601 | 4.5 | 1.84666 / 21 | element 11 |
| 20 | -27.3275 | 1.8 | 1.7552 / 22 | element 12 |
| 21 | 36.2356 | 2.6 | air |  |
| 22 | -215.2877 | 2.8 | 1.84666 / 24 | element 13 |
| 23 | -38.5091 | 0.9 | air |  |
| 24 | -28.6608 | 1.5 | 1.755 / 26 | element 14 |
| 25 | -121.5032 | 39.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.09 | mm | 0.24 | printed | the lens table of Example 6 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08493664-6.ZMX` from the page [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com
  by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this file are the
  printed ones. The printed focal length follows from them.
- The patent also prints the spaces for close focus. Only infinity, the first column, is used here:
  d8 = 3.53723, 7.45531, 13.98947; d13 = 56.782, 2.8812, 34.47, 1.6398, 24; d18 = 3.17811, 12.16083,
  21.37819.
