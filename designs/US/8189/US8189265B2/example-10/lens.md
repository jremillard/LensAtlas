# Fast standard lens with gradient glass, 9 elements, 51.7 mm, f/1.3

- lens: US8189265B2/example-10
- source: US8189265B2
- example: Numerical Example 10, table 10, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass, axial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.3
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: AI

## Description

A fast standard lens by Canon from the patent "Optical element having refractive index distribution
and optical apparatus". It has 9 elements. In one of them the index changes along the axis. Such a
part corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index in the gradient: n(z) = N00 + N01 z + N02 z², where z is the distance from the vertex of the surface
  where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.246 | 3.9 | 1.78000 / 50.0 | element 1 |
| 2 | 352.986 | 0.15 | air |  |
| 3 | 31.116 | 6 | 1.87156 / 31.7 | element 2 |
| 4 | 42.057 | 0.98 | air |  |
| 5 | 52.521 | 2.5 | 1.72943 / 27.0 | element 3 |
| 6 | 21.957 | 8.63 | air |  |
| 7 | infinity | 12.69 | air | stop |
| 8 | -23.658 | 1.4 | gradient | asphere |
| 9 | -27.571 | 1.2 | 1.63827 / 32.8 | element 5 |
| 10 | 106.839 | 8.38 | 1.88500 / 41.0 | element 6 |
| 11 | -31.867 | 0.89 | air |  |
| 12 | -28.313 | 1.2 | 1.70124 / 28.5 | element 7 |
| 13 | 263.741 | 6.7 | 1.88500 / 41.0 | element 8 |
| 14 | -42.979 | 0.15 | air |  |
| 15 | 155.935 | 5.74 | 1.78000 / 50.0 | element 9, asphere |
| 16 | -72.37 | 37.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.045161 | 1.0357E-07 | -6.0253E-10 | 4.8928E-12 | 1.9565E-14 |
| 15 | -4.6127 | -1.6205E-06 | 1.9989E-09 | -4.9032E-12 | 3.8956E-15 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.56385 |
| 1 | 0.5876 | N01 | -0.0039192 |
| 1 | 0.5876 | N02 | -5.1045e-06 |
| 1 | 0.4358 | N00 | 1.59016 |
| 1 | 0.4358 | N01 | -0.00522 |
| 1 | 0.4358 | N02 | -9.0168e-06 |
| 1 | 0.4861 | N00 | 1.57948 |
| 1 | 0.4861 | N01 | -0.0047405 |
| 1 | 0.4861 | N02 | -7.4529e-06 |
| 1 | 0.5461 | N00 | 1.56961 |
| 1 | 0.5461 | N01 | -0.004243 |
| 1 | 0.5461 | N02 | -5.9798e-06 |
| 1 | 0.6563 | N00 | 1.55515 |
| 1 | 0.6563 | N01 | -0.0033607 |
| 1 | 0.6563 | N02 | -3.7538e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.0776 | printed | Numerical Example 10, table 10 in text.md |
| bf | paraxial image distance |  | 37.5 | mm | 0.15 | printed | Numerical Example 10, table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
