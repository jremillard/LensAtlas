# Wide-angle lens, 17 elements, 9.6 mm, f/3.5

- lens: US7365916B2/example-4
- source: US7365916B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.6
- f_number: 3.5
- half_field_deg: 56.45
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide-angle camera lens by Nikon Corporation from the patent "Aspherical lens and optical
instrument using the same". Two of its aspheric surfaces are thin resin layers on glass lenses. The
focal length is 9.6 mm at f/3.5, with a half field of 56.45 degrees.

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
| 1 | 46.0209 | 3 | 1.83481 / 42.72 | element 1 |
| 2 | 29.8742 | 6.55 | air |  |
| 3 | 33.4123 | 2.47 | 1.88300 / 40.77 | element 2 |
| 4 | 13.786 | 0.03 | 1.46450 / 65.77 | resin layer, asphere |
| 5 | 13.786 | 8.5 | air | asphere |
| 6 | 83.4384 | 2 | 1.60300 / 65.47 | element 3 |
| 7 | 21.3241 | 4.1 | air |  |
| 8 | 31.4137 | 0.5 | 1.55389 / 38.09 | resin layer, asphere |
| 9 | 76.9429 | 1.8 | 1.77250 / 49.61 | element 4 |
| 10 | 17.7035 | 6.91 | air |  |
| 11 | 17.2603 | 1.8 | 1.83481 / 42.72 | element 5 |
| 12 | 11.1396 | 9.47 | 1.63980 / 34.47 | element 6 |
| 13 | -69.6428 | 2.05 | air |  |
| 14 | -1066.2089 | 1.31 | 1.83481 / 42.72 | element 7 |
| 15 | 9.7677 | 4.79 | 1.63980 / 34.47 | element 8 |
| 16 | -83.7543 | 2.5 | air |  |
| 17 | infinity | 2.5 | air | stop |
| 18 | 450.6969 | 3.79 | 1.57501 / 41.42 | element 9 |
| 19 | -11.7053 | 2 | 1.83481 / 42.72 | element 10 |
| 20 | 46.2041 | 0.1 | air |  |
| 21 | 32.1479 | 3.76 | 1.51680 / 64.10 | element 11 |
| 22 | -15.2302 | 3.5 | air |  |
| 23 | -54.419 | 0.8 | 1.83481 / 42.72 | element 12 |
| 24 | 28.7972 | 5.16 | 1.49782 / 82.52 | element 13 |
| 25 | -22.8428 | 0.1 | air |  |
| 26 | 47.663 | 7 | 1.49782 / 82.52 | element 14 |
| 27 | -14.7956 | 1 | 1.83400 / 37.16 | element 15 |
| 28 | -21.525 | 39.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.5636 | 8.0712E-06 | -2.4905E-08 | -1.7954E-10 | 2.6353E-13 |
| 5 | -1.5636 | 8.0712E-06 | -2.4905E-08 | -1.7954E-10 | 2.6353E-13 |
| 8 | -3.4604 | -5.188E-05 | -8.9014E-08 | -3.1396E-13 | -2.5652E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.6 | mm | 0.0384 | printed | lens table of Example 4 in text.md |
| bf | image distance | behind the last lens | 39.62 | mm | 0.158 | printed | last thickness of the lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives a wavy error of the aspheric surface 4, a cosine with an amplitude of 0.01
  mm, to study how it lowers the contrast. It is no part of the design and is left out here.
- The table was read by an AI from the text of the patent and traced before it was taken.
