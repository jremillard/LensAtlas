# Zoom lens, 11 elements, 28.85 to 102.83 mm, f/2.88 to 8.14

- lens: US5153776A/example-1
- source: US5153776A
- example: Example 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.85 to 102.83
- f_number: 2.88 to 8.14
- half_field_deg: 36.1 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 11
elements and 1 aspheric surface. The focal length is 28.85 to 102.83 mm at f/2.88 to 8.14, with a
half field of 36.1 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d17 | d23 |
|---|---|---|---|---|---|---|
| 1 | 28.85 | 2.88 | 36.1 | 31.27 | 12.18 | 6.51 |
| 2 | 54.43 | 4.85 | 21.1 | 16.02 | 4.8 | 32.59 |
| 3 | 102.83 | 8.14 | 11.7 | 2 | 1 | 74.07 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.333 | 1.8 | 1.7725 / 49.66 | element 1 |
| 2 | 19.124 | 10.42 | air |  |
| 3 | 180.54 | 1.4 | 1.72916 / 54.68 | element 2 |
| 4 | 95.8 | 0.43 | air |  |
| 5 | 25.676 | 2.75 | 1.80518 / 25.43 | element 3 |
| 6 | 33.182 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 31.551 | 2.82 | 1.56883 / 56.34 | element 4, asphere |
| 9 | 53.64 | 0.08 | air |  |
| 10 | 22.557 | 2.93 | 1.51633 / 64.15 | element 5 |
| 11 | -231.235 | 3.87 | air |  |
| 12 | -56.714 | 1.21 | 1.80518 / 25.43 | element 6 |
| 13 | 26.984 | 1 | air |  |
| 14 | 104.466 | 3.18 | 1.59551 / 39.21 | element 7 |
| 15 | -27.27 | 0.2 | air |  |
| 16 | 48.981 | 2.27 | 1.54739 / 53.55 | element 8 |
| 17 | -41.957 | d17 | air |  |
| 18 | -38.056 | 3.02 | 1.69895 / 30.12 | element 9 |
| 19 | -21.111 | 3.72 | air |  |
| 20 | -18.485 | 1.5 | 1.7725 / 49.66 | element 10 |
| 21 | 56.024 | 3.17 | air |  |
| 22 | -115.228 | 1.7 | 1.69895 / 30.12 | element 11 |
| 23 | -67.121 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -1.0908E-05 | -2.3676E-08 | -2.3232E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.85 | mm | 0.115 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.51 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 54.43 | mm | 0.218 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 32.59 | mm | 0.02 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 102.83 | mm | 0.411 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 74.07 | mm | 0.02 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms E, F and G are of 4th, 6th and 8th order; the text gives the formula without a
  conic constant.
- The radius of surface 9 is missing in the text. The three printed focal lengths and the three
  printed image distances all give the same value, 53.64 (all six agree within 0.01 mm). It is used
  here, not read from the page.
- The aspheric surface is number 8, as the heading of the coefficients says; at surface 9 the light
  would miss the focus by centimetres.
- The table was read by an AI from the text of the patent and traced before it was taken.
