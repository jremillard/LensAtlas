# Zoom lens, 17 elements, 24.7 to 116.39 mm, f/4.12 to 4.14

- lens: US20100220400A1/example-1
- source: US20100220400A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.39
- f_number: 4.12 to 4.14
- half_field_deg: 42.62 to 10.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "ZOOM LENS, OPTICAL APPARATUS EQUIPPED THEREWITH
AND METHOD FOR MANUFACTURING THE ZOOM LENS". It has 17 elements and 3 aspheric surfaces. The focal
length is 24.7 to 116.39 mm at f/4.12 to 4.14, with a half field of 42.62 to 10.14 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.12 | 42.62 | 2.899 | 24.017 | 1.779 | 8.342 | 38.496 |
| 2 | 45.75 | 4.13 | 24.48 | 17.248 | 11.369 | 5.564 | 4.578 | 48.783 |
| 3 | 116.39 | 4.14 | 10.14 | 44.501 | 1.199 | 8.842 | 1.3 | 64.317 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 207.801 | 2 | 1.84666 / 23.77 | element 1 |
| 2 | 84.2787 | 7.595 | 1.593189 / 67.87 | element 2 |
| 3 | -1502.58 | 0.1 | air |  |
| 4 | 57.9483 | 5.6 | 1.755 / 52.29 | element 3 |
| 5 | 142.1986 | d5 | air |  |
| 6 | 1030.3484 | 1.2 | 1.816 / 46.63 | element 4, asphere |
| 7 | 15.8302 | 8.018 | air |  |
| 8 | -31.9349 | 1 | 1.795 / 45.3 | element 5 |
| 9 | -78.0281 | 0.1 | air |  |
| 10 | 60.0996 | 4.2 | 1.84666 / 23.77 | element 6 |
| 11 | -33.408 | 0.537 | air |  |
| 12 | -28.426 | 1 | 1.8061 / 40.94 | element 7 |
| 13 | 1638.3373 | d13 | air | asphere |
| 14 | 51.628 | 2.6 | 1.755 / 52.29 | element 8 |
| 15 | -725.4606 | 1.4 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 30.6214 | 3 | 1.84666 / 23.77 | element 9 |
| 18 | 17.0593 | 6.6 | 1.48749 / 70.45 | element 10 |
| 19 | -88.049 | 0.1 | air |  |
| 20 | 42.1543 | 3.4 | 1.593189 / 67.87 | element 11 |
| 21 | -433.2258 | d21 | air |  |
| 22 | -54.3056 | 3.5 | 1.85026 / 32.35 | element 12 |
| 23 | -17.0745 | 1 | 1.755 / 52.29 | element 13 |
| 24 | 85.6576 | 3 | air |  |
| 25 | -54.2304 | 1 | 1.713 / 53.89 | element 14 |
| 26 | -943.5177 | d26 | air |  |
| 27 | 88.1343 | 5.734 | 1.58913 / 61.18 | element 15, asphere |
| 28 | -24.2775 | 0.1 | air |  |
| 29 | -207.7437 | 6.509 | 1.48749 / 70.45 | element 16 |
| 30 | -19.8055 | 1 | 1.85026 / 32.35 | element 17 |
| 31 | -73.88 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.3187E-05 | -3.1049E-08 | 4.7444E-11 | -3.4386E-14 |
| 13 | 0 | -9.2669E-07 | -2.1215E-08 | 8.5264E-12 | -8.7463E-14 |
| 27 | -31 | -7.1222E-06 | -3.5524E-09 | 4.1974E-11 | -1.1273E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.496 | mm | 0.154 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 45.75 | mm | 0.183 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.783 | mm | 0.195 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 116.39 | mm | 0.466 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.317 | mm | 0.257 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20100220400_Example01P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
