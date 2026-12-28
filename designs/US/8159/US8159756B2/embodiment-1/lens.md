# Zoom lens, 9 elements, 5.16 to 39.11 mm, f/3.36 to 6.06

- lens: US8159756B2/embodiment-1
- source: US8159756B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 39.11
- f_number: 3.36 to 6.06
- half_field_deg: 41.31 to 5.39
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system image pick up
apparatus". It has 9 elements and 6 aspheric surfaces. The focal length is 5.16 to 39.11 mm at
f/3.36 to 6.06, with a half field of 41.31 to 5.39 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.36 | 41.31 | 0.4 | 13.85 | 5.87 | 1.7 | 0.6108 |
| 2 | 14.2 | 4.35 | 15.09 | 7.31 | 4.84 | 6.65 | 5.2 | 0.5976 |
| 3 | 39.11 | 6.06 | 5.39 | 13.54 | 0.5 | 15.48 | 4 | 0.6065 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.309 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 13.937 | 3 | 1.8042 / 46.5 | element 2 |
| 3 | 133.866 | d3 | air |  |
| 4 | 49.193 | 0.8 | 1.8208 / 42.7 | element 3, asphere |
| 5 | 5.854 | 3.241 | air |  |
| 6 | -25.739 | 0.45 | 1.883 / 40.8 | element 4 |
| 7 | 15.763 | 0.1 | air |  |
| 8 | 8.937 | 1.355 | 2.00178 / 19.3 | element 5, asphere |
| 9 | 24.787 | d9 | air | asphere |
| 10 | infinity | 0 | air | stop |
| 11 | 7.537 | 1.56 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -10.569 | 0.108 | air | asphere |
| 13 | 4.248 | 1.378 | 1.497 / 81.6 | element 7 |
| 14 | 60.224 | 0.403 | 1.90366 / 31.3 | element 8 |
| 15 | 3.57 | d15 | air |  |
| 16 | 7.758 | 1.365 | 1.58313 / 59.5 | element 9, asphere |
| 17 | 16.717 | d17 | air |  |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.72 | air |  |
| 20 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | -1.4875E-05 | -4.4302E-07 | 1.4548E-08 | -1.563E-10 | 0 |
| 8 | -0.78071 | -7.0112E-05 | -4.9406E-06 | 4.3804E-07 | 9.6867E-09 | 0 |
| 9 | 0 | -3.9409E-05 | -7.231E-07 | 4.2638E-07 | 1.216E-08 | 0 |
| 11 | 0 | -1.4866E-03 | -2.7099E-04 | 2.7883E-05 | -6.1934E-06 | 7.9746E-09 |
| 12 | 0 | -9.8425E-04 | -2.1958E-04 | 1.2822E-05 | -3.5233E-06 | 0 |
| 16 | 0 | -2.8412E-04 | 5.5677E-06 | -3.8686E-07 | 6.7863E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | the lens table of Embodiment 1 |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | the lens table of Embodiment 1 |
| f_3 | focal length | position 3 | 39.11 | mm | 0.156 | printed | the lens table of Embodiment 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US08159756-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The Zemax file differs from the patent: index of surface 16: 1.58313 here, 1.64831 there.
