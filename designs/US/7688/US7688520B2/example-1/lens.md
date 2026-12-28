# Zoom lens, 11 elements, 6.22 to 29.89 mm, f/2.88 to 4.57

- lens: US7688520B2/example-1
- source: US7688520B2
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.22 to 29.89
- f_number: 2.88 to 4.57
- half_field_deg: 36.78 to 8.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 11 elements and 2 aspheric surfaces. The focal length is 6.22 to 29.89 mm at f/2.88 to
4.57, with a half field of 36.78 to 8.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 6.22 | 2.88 | 36.78 | 0.3 | 17.49 | 4.77 | 5.58 |
| 2 | 13.52 | 3.49 | 18.97 | 8.78 | 6.04 | 5.49 | 10.26 |
| 3 | 29.89 | 4.57 | 8.84 | 20.58 | 2.08 | 16.35 | 8.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.364 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 20.088 | 4 | 1.7725 / 49.6 | element 2 |
| 3 | 66.608 | d3 | air |  |
| 4 | 21.154 | 0.95 | 1.883 / 40.8 | element 3 |
| 5 | 7.854 | 2.52 | air |  |
| 6 | 17.211 | 0.9 | 1.883 / 40.8 | element 4 |
| 7 | 8.731 | 3.14 | air |  |
| 8 | -24.403 | 0.8 | 1.804 / 46.6 | element 5 |
| 9 | 166.576 | 0.2 | air |  |
| 10 | 16.917 | 1.8 | 1.92286 / 18.9 | element 6 |
| 11 | 94.775 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 12.089 | 2.2 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -21.698 | 0.2 | air | asphere |
| 15 | 6.003 | 2.4 | 1.48749 / 70.2 | element 8 |
| 16 | 13.648 | 0.7 | 2.00069 / 25.5 | element 9 |
| 17 | 5.537 | 1.46 | air |  |
| 18 | -19.438 | 1.2 | 1.48749 / 70.2 | element 10 |
| 19 | -10.131 | 0.5 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 15.301 | 2 | 1.48749 / 70.2 | element 11 |
| 22 | 109.326 | d22 | air |  |
| 23 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 1.43178 | -2.01411E-04 | -1.69744E-06 | 2.82246E-08 |
| 14 | -0.618021 | 1.13642E-04 | -6.7066E-07 | 5.94851E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.22 | mm | 0.0249 | printed | the lens table of Example 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | the lens table of Example 1 |
| f_2 | focal length | position 2 | 13.52 | mm | 0.0541 | printed | the lens table of Example 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | the lens table of Example 1 |
| f_3 | focal length | position 3 | 29.89 | mm | 0.12 | printed | the lens table of Example 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07688520-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
