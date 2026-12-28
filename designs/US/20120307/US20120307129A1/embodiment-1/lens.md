# Zoom lens, 18 elements, 16.48 to 48.5 mm, f/2.89

- lens: US20120307129A1/embodiment-1
- source: US20120307129A1
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 48.5
- f_number: 2.89
- half_field_deg: 42.75 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "ZOOM LENS AND IMAGING APPARATUS". It has 18
elements and 2 aspheric surfaces. The focal length is 16.48 to 48.5 mm at f/2.89, with a half field
of 42.75 to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 2.89 | 42.75 | 2.43 | 13.35 | 7.54 | 37.34 |
| 2 | 28.28 | 2.89 | 27.15 | 14.09 | 6.08 | 3.11 | 47.98 |
| 3 | 48.5 | 2.89 | 16.5 | 25.76 | 1.1 | 1 | 59.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 546.11 | 1.5 | 1.84666 / 23.7 | element 1 |
| 2 | 87.316 | 6.5 | 1.8042 / 46.5 | element 2 |
| 3 | -1328.7 | 0.15 | air |  |
| 4 | 46.384 | 4.98 | 1.8042 / 46.5 | element 3 |
| 5 | 107.566 | d5 | air |  |
| 6 | 94.01 | 0.2 | 1.5342 / 41.7 | element 4, asphere |
| 7 | 50.611 | 0.9 | 1.91082 / 35.2 | element 5 |
| 8 | 14.013 | 7.27 | air |  |
| 9 | -37.64 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 52.394 | 0.3 | air |  |
| 11 | 34.2 | 4.5 | 1.64769 / 33.8 | element 7 |
| 12 | -34.2 | 2.19 | air |  |
| 13 | -16.454 | 0.9 | 1.7725 / 49.6 | element 8 |
| 14 | 126.01 | 3.1 | 1.84666 / 23.8 | element 9 |
| 15 | -34.252 | d15 | air |  |
| 16 | infinity | 1.3 | air | stop |
| 17 | 42.385 | 4.29 | 1.80611 / 40.7 | element 10 |
| 18 | -58.895 | 0.2 | air |  |
| 19 | 32.06 | 3.62 | 1.497 / 81.6 | element 11 |
| 20 | 341.362 | 2.49 | air |  |
| 21 | -38.864 | 1 | 1.83481 / 42.7 | element 12 |
| 22 | 43.518 | d22 | air |  |
| 23 | 26.197 | 7 | 1.497 / 81.6 | element 13 |
| 24 | -38.11 | 0.5 | air |  |
| 25 | -379.68 | 2 | 1.90366 / 31.3 | element 14 |
| 26 | 80.008 | 0.3 | 1.5342 / 41.7 | element 15 |
| 27 | 231.713 | 2.45 | air | asphere |
| 28 | -79.73 | 0.9 | 1.84666 / 23.8 | element 16 |
| 29 | 40 | 5.02 | 1.497 / 81.6 | element 17 |
| 30 | -49.83 | 0.2 | air |  |
| 31 | 122.57 | 4.75 | 1.62004 / 36.3 | element 18 |
| 32 | -31.834 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 4.4 | 2.35559E-05 | -6.0351E-08 | 3.97207E-10 | -1.64571E-12 | 0 |
| 27 | 0 | 3.58853E-05 | 1.32515E-08 | 1.07342E-10 | -1.35072E-13 | 3.67325E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | the lens table of Embodiment 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.34 | mm | 0.149 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 28.28 | mm | 0.113 | printed | the lens table of Embodiment 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.98 | mm | 0.192 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | the lens table of Embodiment 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 59.87 | mm | 0.239 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20120307129_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
- An AI read the variable spaces from the text of the patent.
- The term E is printed once, for surface 6 or 27. It is given to surface 27, because at surface 6
  it would bend the rim by several centimeters.
