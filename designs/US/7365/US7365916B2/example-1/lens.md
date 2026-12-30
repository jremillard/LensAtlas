# Wide-angle lens, 17 elements, 9.6 mm, f/2.8

- lens: US7365916B2/example-1
- source: US7365916B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.6
- f_number: 2.8
- half_field_deg: 56.45
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide-angle camera lens by Nikon Corporation from the patent "Aspherical lens and optical
instrument using the same". Two of its aspheric surfaces are thin resin layers on glass lenses. The
focal length is 9.6 mm at f/2.8, with a half field of 56.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints kappa = 1 + K. Here K = kappa - 1.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.021 | 3 | 1.83481 / 42.72 | element 1 |
| 2 | 29.874 | 6.55 | air |  |
| 3 | 33.5 | 2.47 | 1.74443 / 49.52 | element 2 |
| 4 | 13.772 | 0.03 | 1.55389 / 38.09 | resin layer, asphere |
| 5 | 13.772 | 8.5 | air | asphere |
| 6 | 163.146 | 2 | 1.60300 / 65.47 | element 3 |
| 7 | 23.114 | 4.87 | air |  |
| 8 | 37.114 | 0.5 | 1.55389 / 38.09 | resin layer, asphere |
| 9 | 181.741 | 1.8 | 1.77250 / 49.61 | element 4 |
| 10 | 22.751 | 6.91 | air |  |
| 11 | 25.47 | 1.8 | 1.83481 / 42.72 | element 5 |
| 12 | 11.762 | 9.47 | 1.63980 / 34.47 | element 6 |
| 13 | -33.113 | 2.05 | air |  |
| 14 | -71.189 | 1.31 | 1.83481 / 42.72 | element 7 |
| 15 | 10.601 | 4.79 | 1.63980 / 34.47 | element 8 |
| 16 | -62.129 | 2.5 | air |  |
| 17 | infinity | 2.5 | air | stop |
| 18 | 54.894 | 4.07 | 1.57501 / 41.42 | element 9 |
| 19 | -13.69 | 2 | 1.83481 / 42.72 | element 10 |
| 20 | 37.498 | 0.53 | air |  |
| 21 | 34.587 | 4.28 | 1.51680 / 64.10 | element 11 |
| 22 | -14.289 | 3.5 | air |  |
| 23 | -58.212 | 0.8 | 1.83481 / 42.72 | element 12 |
| 24 | 29.361 | 4.99 | 1.49782 / 82.52 | element 13 |
| 25 | -24.803 | 0.1 | air |  |
| 26 | 52.219 | 7 | 1.49782 / 82.52 | element 14 |
| 27 | -16.177 | 1 | 1.83400 / 37.16 | element 15 |
| 28 | -25.249 | 39.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.5636 | 7.8427E-06 | -5.7179E-08 | -1.7445E-10 | 4.1395E-13 |
| 5 | -1.5636 | 7.8427E-06 | -5.7179E-08 | -1.7445E-10 | 4.1395E-13 |
| 8 | -3.4604 | -6.0804E-05 | -3.8043E-08 | -8.5317E-10 | 6.4739E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.6 | mm | 0.0384 | printed | lens table of Example 1 in text.md |
| bf | image distance | behind the last lens | 39.58 | mm | 0.158 | printed | last thickness of the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives a wavy error of the aspheric surface 4, a cosine with an amplitude of 0.01
  mm, to study how it lowers the contrast. It is no part of the design and is left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
