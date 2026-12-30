# Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-11
- source: US7126759B2
- example: Example 11, table 11 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.64 to 15.39
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.64 to
15.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.64 | 25.0812 | 39.3545 | 1.35 | 20.5469 | 39.81891 |
| 2 | 31.4 | 2.89 | 25.09 | 23.1495 | 13.1373 | 12.9582 | 14.9847 | 44.52157 |
| 3 | 53.4 | 2.89 | 15.39 | 20.0828 | 1.75 | 27.6481 | 6.9399 | 52.92712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.6513 | 2.5 | 1.7432 / 49.32 | element 1 |
| 2 | 23.6527 | d2 | air | asphere |
| 3 | -49.9444 | 1.3 | 1.56907 / 71.31 | element 2 |
| 4 | 113.1596 | 2.9289 | 1.80518 / 25.43 | element 3 |
| 5 | -830.9597 | d5 | air |  |
| 6 | 104.5105 | 3.7346 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -114.5393 | 0.1 | air |  |
| 8 | 189.2979 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 35.3862 | 5.0695 | 1.618 / 63.38 | element 6 |
| 10 | -176.5596 | 4.9882 | air |  |
| 11 | 56.691 | 5.002 | 1.7859 / 44.2 | element 7, asphere |
| 12 | -234.1086 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 172.3609 | 3.7322 | 1.84666 / 23.78 | element 8 |
| 15 | -28.5367 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 86.6859 | 1.9 | air |  |
| 17 | -39.2371 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 112.6098 | d18 | air |  |
| 19 | -133.1178 | 3.3252 | 1.49782 / 82.52 | element 11 |
| 20 | -28.5516 | 0.1567 | air |  |
| 21 | 211.5776 | 2.3737 | 1.618 / 63.38 | element 12 |
| 22 | -75.1409 | 0.1 | air |  |
| 23 | 51.6235 | 4.8972 | 1.49782 / 82.52 | element 13 |
| 24 | -34.3849 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -427.3116 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.2838E-06 | -7.5649E-10 | 1.1587E-11 | -1.7728E-14 | 9.5593E-18 |
| 6 | 0 | -1.8901E-06 | -8.1845E-10 | 3.9874E-12 | 0 | 0 |
| 11 | 0 | 1.2385E-06 | 5.6763E-10 | -1.0883E-12 | -7.5916E-16 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 11, table 11 in text.md |
| f_2 | focal length | position 2 | 31.4 | mm | 0.126 | printed | Example 11, table 11 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 11, table 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
