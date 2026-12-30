# Zoom lens, 14 elements, 16.5 to 49.5 mm, f/2.89

- lens: US7126759B2/example-1
- source: US7126759B2
- example: Example 1, table 1 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 49.5
- f_number: 2.89
- half_field_deg: 43.4 to 16.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 3
aspheric surfaces. The focal length is 16.5 to 49.5 mm at f/2.89, with a half field of 43.4 to 16.55
degrees. The table gives 3 positions.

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
| 1 | 16.5 | 2.89 | 43.4 | 43.7736 | 1.35 | 18.1942 | 38.59974 |
| 2 | 30.67 | 2.89 | 25.55 | 14.3103 | 14.0472 | 11.4543 | 43.10565 |
| 3 | 49.5 | 2.89 | 16.55 | 2.376 | 25.9879 | 3.4629 | 52.30928 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.2729 | 2.5 | 1.744429 / 49.52 | element 1 |
| 2 | 23.2876 | 22.7082 | air | asphere |
| 3 | -64.3264 | 1.3 | 1.5924 / 68.33 | element 2 |
| 4 | 94.5578 | 2.9406 | 1.80518 / 25.43 | element 3 |
| 5 | 2047.8525 | d5 | air |  |
| 6 | 212.8974 | 3.1597 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -110.2891 | 0.1 | air |  |
| 8 | 122.316 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 34.9545 | 5.0514 | 1.618 / 63.38 | element 6 |
| 10 | -171.312 | 4.698 | air |  |
| 11 | 50.7936 | 5.3 | 1.739929 / 49.25 | element 7, asphere |
| 12 | -290.3704 | d12 | air |  |
| 13 | infinity | 1.2 | air | stop |
| 14 | 185.3843 | 3.7 | 1.84666 / 23.78 | element 8 |
| 15 | -28.5773 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 110.086 | 1.9 | air |  |
| 17 | -41.1906 | 1 | 1.804 / 46.58 | element 10 |
| 18 | 84.5433 | d18 | air |  |
| 19 | -115.2418 | 5 | 1.56907 / 71.31 | element 11 |
| 20 | -34.7029 | 0.1 | air |  |
| 21 | -1329.5201 | 4 | 1.618 / 63.38 | element 12 |
| 22 | -42.2832 | 0.1 | air |  |
| 23 | 48.4541 | 5.3788 | 1.49782 / 82.52 | element 13 |
| 24 | -32.1426 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -732.5906 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.0525E-06 | 6.1104E-10 | 8.188E-12 | -1.4656E-14 | 1.147E-17 |
| 6 | 0 | -2.0928E-06 | 1.2437E-09 | 1.6582E-12 | 0 | 0 |
| 11 | 0 | 1.8287E-06 | -7.9932E-10 | 5.2004E-13 | -1.7145E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | Example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 30.67 | mm | 0.123 | printed | Example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 49.5 | mm | 0.198 | printed | Example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 10 is printed as 0.9881, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  4.698: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
