# Zoom lens, 16 elements, 18.56 to 130.89 mm, f/3.61 to 5.79

- lens: US20130155294A1/example-1
- source: US20130155294A1
- example: Example 1 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.56 to 130.89
- f_number: 3.61 to 5.79
- half_field_deg: 39.05 to 6.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SONY CORPORATION from the patent "ZOOM LENS AND IMAGE PICKUP UNIT". It has 16
elements and 2 aspheric surfaces. The focal length is 18.56 to 130.89 mm at f/3.61 to 5.79, with a
half field of 39.05 to 6.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 18.56 | 3.61 | 39.05 | 2.02 | 21.83 | 8 | 38.5324 |
| 2 | 50.01 | 4.43 | 15.45 | 24.48 | 9.26 | 3.15 | 59.3948 |
| 3 | 130.89 | 5.79 | 6.1 | 42.45 | 1.4 | 1 | 83.6012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.241 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 61.395 | 6.94 | 1.72916 / 54.67 | element 2 |
| 3 | 732.741 | 0.1 | air |  |
| 4 | 63.071 | 4 | 1.7725 / 49.62 | element 3 |
| 5 | 175.58 | d5 | air |  |
| 6 | 98.407 | 0.15 | 1.5342 / 41.73 | element 4, asphere |
| 7 | 60 | 0.9 | 1.83481 / 42.72 | element 5 |
| 8 | 14.443 | 6.07 | air |  |
| 9 | -29.082 | 0.9 | 1.7725 / 49.62 | element 6 |
| 10 | 51.963 | 0.25 | air |  |
| 11 | 35.964 | 4.74 | 1.84666 / 23.78 | element 7 |
| 12 | -35.964 | 1.73 | air |  |
| 13 | -19.265 | 0.9 | 1.7725 / 49.62 | element 8 |
| 14 | -52.037 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 28.265 | 1.3 | 1.83481 / 42.72 | element 9 |
| 17 | 18.569 | 4.77 | 1.56384 / 60.83 | element 10 |
| 18 | -53.766 | 1.02 | air |  |
| 19 | -23.678 | 0.9 | 1.83481 / 42.72 | element 11 |
| 20 | -39.467 | d20 | air |  |
| 21 | 20.064 | 7 | 1.497 / 81.61 | element 12 |
| 22 | -38.092 | 1.3 | air |  |
| 23 | 43.493 | 0.15 | 1.5342 / 41.73 | element 13, asphere |
| 24 | 68.034 | 0.9 | 1.834 / 37.34 | element 14 |
| 25 | 22.16 | 4.12 | air |  |
| 26 | 104.165 | 1.72 | 1.51742 / 52.15 | element 15 |
| 27 | 21.556 | 6 | 1.48749 / 70.44 | element 16 |
| 28 | -68.385 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 1 | 1.728E-05 | -1.468E-08 | -4.855E-11 | 7.204E-13 | 0 |
| 23 | -3.15 | -4.01E-05 | -8.455E-08 | -8.174E-10 | 5.619E-12 | -2.246E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.56 | mm | 0.0742 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 50.01 | mm | 0.2 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 130.89 | mm | 0.524 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US20130155294_Example01P.zmx` from the page
  [primes](https://www.lens-designs.com/photographic-primes) of lens-designs.com by Daniel J.
  Reiley, downloaded 2026-12-28. Prepared by Bill Claff (photonstophotos.net). See NOTICE.md. All
  numbers in this file are the printed ones. The printed focal length follows from them.
