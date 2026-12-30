# Fast standard lens with gradient glass, 9 elements, 51.7 mm, f/1.3

- lens: US8189265B2/example-6
- source: US8189265B2
- example: Numerical Example 6, table 6, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass, radial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 51.7
- f_number: 1.3
- half_field_deg: 22.71
- wavelength_um: 0.5876
- reading: AI

## Description

A fast standard lens by Canon from the patent "Optical element having refractive index distribution
and optical apparatus". It has 9 elements. In one of them the index changes from the middle to the
rim. Such a part corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index in the gradient: n(r) = N0 + N1 r² + N2 r⁴, where r is the distance from the axis. It does not
  change along the axis. N1 and N2 are Nr2 and Nr4 of the patent.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.71 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.208 | 3.78 | 1.78000 / 50.0 | element 1 |
| 2 | 806.522 | 0.15 | air |  |
| 3 | 31.79 | 6 | 1.88123 / 37.9 | element 2 |
| 4 | 47.156 | 1.06 | air |  |
| 5 | 62.79 | 2.37 | 1.64017 / 32.7 | element 3 |
| 6 | 21.99 | 8.69 | air |  |
| 7 | infinity | 4.72 | air | stop |
| 8 | infinity | 5 | gradient |  |
| 9 | infinity | 4.34 | air |  |
| 10 | -24.176 | 1.94 | 1.69192 / 29.8 | element 5 |
| 11 | 159.53 | 8.5 | 1.88500 / 41.0 | element 6 |
| 12 | -32.556 | 0.72 | air |  |
| 13 | -29.413 | 1.6 | 1.72810 / 27.1 | element 7 |
| 14 | -2008 | 5.55 | 1.84993 / 43.4 | element 8 |
| 15 | -42 | 0.15 | air |  |
| 16 | 138.393 | 5.93 | 1.88500 / 41.0 | element 9, asphere |
| 17 | -70.581 | 37.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -1.5812 | -1.4579E-06 | 1.8057E-09 | -3.9492E-12 | 3.2039E-15 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.51633 | 4.1114E-05 | -5.3196E-10 |
| 1 | 0.4358 | 1.52621 | 5.5357E-05 | -9.4381E-10 |
| 1 | 0.4861 | 1.52191 | 5.0031E-05 | -7.7741E-10 |
| 1 | 0.5461 | 1.51825 | 4.4600E-05 | -6.2287E-10 |
| 1 | 0.6563 | 1.51386 | 3.5191E-05 | -3.9291E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.7 | mm | 0.0776 | printed | Numerical Example 6, table 6 in text.md |
| bf | paraxial image distance |  | 37.51 | mm | 0.15 | printed | Numerical Example 6, table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
