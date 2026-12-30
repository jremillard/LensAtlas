# Zoom lens, 14 elements, 17.55 to 52.7 mm, f/2.89

- lens: US7126759B2/example-6
- source: US7126759B2
- example: Example 6, table 6 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 52.7
- f_number: 2.89
- half_field_deg: 41.64 to 15.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 17.55 to 52.7 mm at f/2.89, with a half field of 41.64 to
15.61 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.64 | 42.2941 | 1.35 | 15.7033 | 38.60001 |
| 2 | 33.28 | 2.89 | 23.84 | 13.0696 | 15.1839 | 9.6663 | 42.64973 |
| 3 | 52.7 | 2.89 | 15.61 | 1.75 | 26.0509 | 3.4291 | 51.97335 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.9118 | 2.5 | 1.744429 / 49.55 | element 1 |
| 2 | 23.9592 | 22.1602 | air | asphere |
| 3 | -70.9994 | 1.3 | 1.49782 / 82.52 | element 2 |
| 4 | 70.5855 | 4 | 1.80518 / 25.43 | element 3 |
| 5 | 237.2767 | d5 | air |  |
| 6 | 120.3497 | 5 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -95.2433 | 0.1 | air |  |
| 8 | 75.8194 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 28.77 | 5.37 | 1.618 / 63.38 | element 6 |
| 10 | 219.8396 | 5.3096 | air |  |
| 11 | 49.5255 | 5.2968 | 1.744429 / 49.55 | element 7, asphere |
| 12 | -452.9605 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 271.7867 | 3.9927 | 1.84666 / 23.78 | element 8 |
| 15 | -24.9597 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 121.7054 | 1.9 | air |  |
| 17 | -34.9526 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 90.351 | d18 | air |  |
| 19 | -334.0058 | 5 | 1.56907 / 71.31 | element 11 |
| 20 | -29.0821 | 0.1 | air |  |
| 21 | 105.5941 | 3.3136 | 1.56907 / 71.31 | element 12 |
| 22 | -70.6726 | 0.1 | air |  |
| 23 | 53.5984 | 4.8476 | 1.48749 / 70.24 | element 13 |
| 24 | -33.5783 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | 910.5357 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.1426E-06 | -6.8157E-10 | 1.4532E-11 | -2.6621E-14 | 1.9986E-17 |
| 6 | 0 | -1.8081E-06 | 6.1913E-10 | 1.3776E-12 | 0 | 0 |
| 11 | 0 | 1.8937E-06 | -1.4658E-10 | 6.8113E-13 | -1.8085E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 6, table 6 in text.md |
| f_2 | focal length | position 2 | 33.28 | mm | 0.133 | printed | Example 6, table 6 in text.md |
| f_3 | focal length | position 3 | 52.7 | mm | 0.211 | printed | Example 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The table was read by an AI from the text of the patent and traced before it was taken.
