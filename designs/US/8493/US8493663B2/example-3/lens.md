# Wide zoom projection lens, 12.7 to 14.4 mm, f/2

- lens: US8493663B2/example-3
- source: US8493663B2
- example: Numerical Example 3, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 12.7 to 14.4
- f_number: 2
- half_field_deg: 37 to 33.7
- wavelength_um: 0.5876
- reading: AI

## Description

A wide projection lens by Canon for liquid crystal projectors, traced from the screen. The long
glass blocks behind it combine the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1210 from surface 1.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d1 | d2 | d3 | d4 |
|---|---|---|---|---|---|---|
| 1 | 12.7 | 37 | 13.08 | 54.81 | 7.96 | 0.1 |
| 2 | 14.4 | 33.7 | 5.7 | 59.77 | 3.63 | 3.19 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.92 | 3.5 | 1.773 / 49.6 | element 1 |
| 2 | 31.39 | 6.14 | air |  |
| 3 | 43.68 | 3.5 | 1.773 / 49.6 | element 2 |
| 4 | 26.32 | 7.62 | air |  |
| 5 | infinity | 4 | 1.497 / 70.2 | element 3, asphere |
| 6 | 67.22 | d1 | air | asphere |
| 7 | 422.83 | 3 | 1.755 / 52.3 | element 4 |
| 8 | 45.28 | 24.75 | air |  |
| 9 | -98.15 | 3 | 1.808 / 22.8 | element 5 |
| 10 | 52.28 | 12.78 | 1.717 / 29.5 | element 6 |
| 11 | -73.71 | 0.1 | air |  |
| 12 | 105.49 | 10.91 | 1.699 / 30.1 | element 7 |
| 13 | -77.58 | d2 | air |  |
| 14 | 1409.79 | 2.37 | 1.750 / 35.3 | element 8 |
| 15 | -56.57 | 0.14 | air |  |
| 16 | -49.08 | 1.5 | 1.801 / 35.0 | stop, element 9 |
| 17 | 20.13 | 3.74 | 1.805 / 25.4 | element 10 |
| 18 | 112.47 | d3 | air |  |
| 19 | 70.51 | 1.5 | 1.839 / 37.2 | element 11 |
| 20 | 27.04 | 10.07 | 1.497 / 81.6 | element 12 |
| 21 | -19.6 | 0.21 | air |  |
| 22 | -19.53 | 1.62 | 1.834 / 37.2 | element 13 |
| 23 | 74.87 | 8.16 | 1.497 / 81.6 | element 14 |
| 24 | -38.76 | 0.1 | air |  |
| 25 | -468.22 | 4.77 | 1.487 / 70.2 | element 15 |
| 26 | -57.06 | 0.1 | air |  |
| 27 | 249.77 | 11.65 | 1.497 / 81.6 | element 16 |
| 28 | -37.6 | d4 | air |  |
| 29 | 106.3 | 3.81 | 1.812 / 25.4 | element 17 |
| 30 | infinity | 1.88 | air |  |
| 31 | infinity | 32 | 1.517 / 64.2 | element 18 |
| 32 | infinity | 5 | air |  |
| 33 | infinity | 21 | 1.805 / 25.4 | element 19 |
| 34 | infinity | 8.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 3.756E-05 | -7.149E-08 | 8.587E-11 | -7.387E-14 |
| 6 | 0 | 3.357E-05 | -6.649E-08 | 1.09E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.7 | mm | 0.068 | printed | lens table of Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 14.4 | mm | 0.15 | printed | lens table of Numerical Example 3 in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 8.13 | mm | 0.1 | printed | last thickness |
| im_2 | paraxial image distance from the last surface | position 2 | 8.13 | mm | 0.1 | printed | last thickness |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indices are printed with three decimals, and the focal lengths of the text are rounded.
- The focal lengths of the table are up to 0.82 % off the printed ones: the indices are printed with
  three decimals only.
- The table was read by an AI from the text of the patent and traced before it was taken.
