# Zoom lens, 14 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-9
- source: US7126759B2
- example: Example 9, table 9 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.64 to 15.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 14 elements and 2
aspheric surfaces. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.64 to
15.38 degrees. The table gives 3 positions.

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
| 1 | 17.55 | 2.89 | 41.64 | 42.5036 | 3.377 | 16.5271 | 38.74496 |
| 2 | 33.28 | 2.89 | 23.73 | 13.0717 | 17.2945 | 10.3755 | 43.12337 |
| 3 | 53.4 | 2.89 | 15.38 | 1.7576 | 29.7755 | 3.1704 | 51.7502 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.005 | 2.5 | 1.796681 / 45.37 | element 1 |
| 2 | 23.6632 | 22.6015 | air | asphere |
| 3 | -53.0877 | 1.3 | 1.56907 / 71.31 | element 2 |
| 4 | 147.3487 | 3.1049 | 1.80518 / 25.43 | element 3 |
| 5 | -247.1033 | d5 | air |  |
| 6 | 101.4149 | 4.3103 | 1.6779 / 55.34 | element 4, asphere |
| 7 | -109.1898 | 0.1 | air |  |
| 8 | 140.9023 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 35.0192 | 6 | 1.618 / 63.38 | element 6 |
| 10 | infinity | 1.393 | air |  |
| 11 | 46.8922 | 4.7772 | 1.804 / 46.58 | element 7 |
| 12 | 1488.0121 | d12 | air |  |
| 13 | infinity | 1.4911 | air | stop |
| 14 | 1187.0445 | 4 | 1.84666 / 23.78 | element 8 |
| 15 | -24.5906 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 193.7074 | 1.7281 | air |  |
| 17 | -35.6829 | 2 | 1.804 / 46.58 | element 10 |
| 18 | 101.5499 | d18 | air |  |
| 19 | -183.6244 | 5 | 1.49782 / 82.52 | element 11 |
| 20 | -27.0329 | 0.1 | air |  |
| 21 | 164.3441 | 3.9943 | 1.618 / 63.38 | element 12 |
| 22 | -88.5316 | 0.1 | air |  |
| 23 | 50.7138 | 5.3451 | 1.49782 / 82.52 | element 13 |
| 24 | -33.3941 | 1 | 1.84666 / 23.78 | element 14 |
| 25 | -315.0653 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 4.3841E-06 | -1.4696E-09 | 1.7483E-11 | -3.1428E-14 | 2.2738E-17 |
| 6 | 0 | -1.051E-08 | -4.1186E-10 | 1.2138E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 9, table 9 in text.md |
| f_2 | focal length | position 2 | 33.28 | mm | 0.133 | printed | Example 9, table 9 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 10 is printed as 1.0000, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  1.393: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
