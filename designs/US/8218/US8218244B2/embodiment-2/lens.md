# Zoom lens, 8 elements, 4.5 to 12.5 mm

- lens: US8218244B2/embodiment-2
- source: US8218244B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 12.5
- f_number: not given
- half_field_deg: 33.7 to 13.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by A-Optronics Technology Inc. from the patent "Miniature zoom lens". It has 8 elements
and 8 aspheric surfaces. The focal length is 4.5 to 12.5 mm, with a half field of 33.7 to 13.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7, as in the Zemax file.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|
| 1 | 4.5 | not given | 33.7 | 9.08 | 1.24 | 5.3029 |
| 2 | 7.7 | not given | 21.2 | 4.91 | 8.49 | 2.0403 |
| 3 | 12.5 | not given | 13.5 | 0.45 | 13.4 | 1.3301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.65 | 0.56 | 1.83 / 42.7 | element 1 |
| 2 | 6.2 | 1.84 | air |  |
| 3 | -35.06 | 6 | 1.53 / 56 | element 2, asphere |
| 4 | 16.97 | 0.52 | air | asphere |
| 5 | 24.01 | 0.9 | 1.85 / 23.8 | element 3 |
| 6 | -59.45 | d6 | air |  |
| 7 | infinity | 0.15 | air | stop |
| 8 | 6 | 1 | 1.53 / 56 | element 4, asphere |
| 9 | 897.51 | 0.07 | air | asphere |
| 10 | 4.29 | 1.73 | 1.53 / 56 | element 5, asphere |
| 11 | 20.47 | 0.23 | air | asphere |
| 12 | 6.01 | 0.53 | 1.92 / 18.9 | element 6 |
| 13 | 2.89 | 0.64 | air |  |
| 14 | 9.22 | 0.7 | 1.53 / 56 | element 7, asphere |
| 15 | 9.08 | d15 | air | asphere |
| 16 | -81.85 | 1.58 | 1.53 / 56 | element 8 |
| 17 | -7.9 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -7.19 | -1.29E-04 | -3.15E-05 | 6.15E-06 | -3.67E-07 | 4.91E-09 | 4.77E-10 | -1.72E-11 |
| 4 | 8.66 | -5.02E-04 | -4E-05 | 7.91E-06 | -2.94E-07 | -4.58E-08 | 4.78E-09 | -1.35E-10 |
| 8 | -0.27 | -9.05E-04 | 5.76E-05 | -2.46E-06 | -1.27E-06 | 2.5E-07 | 1.29E-07 | -2.62E-08 |
| 9 | -3.56 | -2.64E-04 | 1.36E-04 | 5.27E-06 | -8.35E-06 | 1.26E-06 | 5E-08 | -2.74E-08 |
| 10 | 0 | 9.2E-04 | 1.32E-04 | 3.25E-06 | 1.18E-06 | -5.03E-07 | -7.53E-09 | 0 |
| 11 | 0 | 1.97E-03 | 7.11E-05 | 2.84E-05 | 5.72E-07 | -8E-07 | -9.9E-09 | 0 |
| 14 | 0 | -9.95E-05 | -1.65E-04 | -4.06E-05 | -4.45E-06 | 0 | 0 | 0 |
| 15 | 0 | 3.32E-04 | -1.42E-04 | -4.34E-05 | -3.77E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.051 | printed | the lens table of Embodiment 2 |
| f_2 | focal length | position 2 | 7.7 | mm | 0.051 | printed | the lens table of Embodiment 2 |
| f_3 | focal length | position 3 | 12.5 | mm | 0.051 | printed | the lens table of Embodiment 2 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08218244-2.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- An aspheric term differs between the Zemax file and the patent: surface 9, power 8: 5.27e-06 here,
  5.17e-06 there (size only). The printed one is used.
