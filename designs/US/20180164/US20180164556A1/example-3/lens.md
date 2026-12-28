# Zoom lens, 17 elements, 11.29 to 17.62 mm

- lens: US20180164556A1/example-3
- source: US20180164556A1
- example: Example 3 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.29 to 17.62
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens from the patent "ZOOMING OPTICAL SYSTEM". It has 17 elements and 3 aspheric surfaces.
The focal length is 11.29 to 17.62 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d17 | d21 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 11.29 | not given | not given | 14.885 | 3.792 | 6.037 | 36.7179 |
| 2 | 14.03 | not given | not given | 7.647 | 6.807 | 3.691 | 40.8518 |
| 3 | 17.62 | not given | not given | 1.664 | 9.087 | 0.989 | 47.3763 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.207 | 1.91 | 1.65 / 60.2 | element 1 |
| 2 | 25.298 | 0.18 | air |  |
| 3 | 24.406 | 3 | 1.52538 / 56.3 | element 2 |
| 4 | 12.814 | 6.776 | air | asphere |
| 5 | 24.325 | 1.7 | 1.816 / 46.6 | element 3 |
| 6 | 14.951 | 8.395 | air |  |
| 7 | -34.415 | 1.381 | 1.80999 / 46.5 | element 4 |
| 8 | 19.117 | 4.771 | 1.56247 / 42.2 | element 5 |
| 9 | 196.04 | 0.5 | air |  |
| 10 | 31.675 | 9.174 | 1.54 / 48.5 | element 6 |
| 11 | -16.348 | 1.449 | 1.804 / 46.6 | element 7 |
| 12 | -34.521 | d12 | air |  |
| 13 | 36.312 | 1.404 | 1.85 / 25.1 | element 8 |
| 14 | 18.782 | 4.781 | 1.61702 / 36.3 | element 9 |
| 15 | -71.849 | 4.8 | air |  |
| 16 | 76.485 | 2.58 | 1.60342 / 38 | element 10 |
| 17 | -122.375 | d17 | air |  |
| 18 | infinity | 2.873 | air | stop |
| 19 | -35.565 | 1.22 | 1.804 / 46.6 | element 11 |
| 20 | 19.977 | 3.359 | 1.84666 / 23.8 | element 12 |
| 21 | 91.242 | d21 | air |  |
| 22 | 25.941 | 6.207 | 1.497 / 81.6 | element 13 |
| 23 | -27.244 | 0.25 | air | asphere |
| 24 | -95.569 | 0.2 | 1.52972 / 42.7 | element 14, asphere |
| 25 | -91.464 | 1.2 | 1.9165 / 31.6 | element 15 |
| 26 | 19.827 | 6.652 | 1.497 / 81.6 | element 16 |
| 27 | -78.444 | 0.15 | air |  |
| 28 | 73.631 | 6.975 | 1.497 / 81.6 | element 17 |
| 29 | -27.186 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | 1.12E-05 | -4.885E-08 | 2.045E-10 | -1.364E-12 | 1.438E-15 |
| 23 | 0 | 3.473E-05 | -3.918E-07 | 3.588E-09 | -1.068E-11 | 0 |
| 24 | 0 | 2.382E-06 | -3.54E-07 | 3.245E-09 | -8.728E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.29 | mm | 0.0452 | printed | the lens table of Example 3 |
| f_2 | focal length | position 2 | 14.03 | mm | 0.0561 | printed | the lens table of Example 3 |
| f_3 | focal length | position 3 | 17.62 | mm | 0.0705 | printed | the lens table of Example 3 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20180164556_Example03P.zmx` from the page
  [zooms](https://www.lens-designs.com/photographic-zooms) of lens-designs.com by Daniel J. Reiley,
  downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All numbers in
  this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
