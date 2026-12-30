# Telephoto lens with gradient glass, 15 elements, 294 mm, f/4.14

- lens: US8189265B2/example-8
- source: US8189265B2
- example: Numerical Example 8, table 8, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass, axial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from the patent "Optical element having refractive index distribution and
optical apparatus". It has 15 elements. In one of them the index changes along the axis. Such a part
corrects color errors that normal glass leaves.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index in the gradient: n(z) = N00 + N01 z + N02 z², where z is the distance from the vertex of the surface
  where the glass begins, positive to the right.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200.331 | 9.05 | 1.48749 / 70.2 | element 1 |
| 2 | -143.674 | 2.5 | gradient |  |
| 3 | -143.674 | 0.15 | air |  |
| 4 | 113.24 | 6.39 | 1.56384 / 60.7 | element 3 |
| 5 | 976.586 | 3.93 | air |  |
| 6 | -168.592 | 3.4 | 1.85026 / 32.3 | element 4 |
| 7 | 583.173 | 27.68 | air |  |
| 8 | 76.22 | 7.56 | 1.48749 / 70.2 | element 5 |
| 9 | -607.692 | 6.13 | air |  |
| 10 | 71.492 | 3 | 1.59270 / 35.3 | element 6 |
| 11 | 46.263 | 9.17 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | infinity | 4 | air |  |
| 14 | 288.232 | 3.55 | 1.80518 / 25.4 | element 7 |
| 15 | -108.993 | 2 | 1.88300 / 40.8 | element 8 |
| 16 | 81.708 | 24.81 | air |  |
| 17 | 199.163 | 1.6 | 1.67270 / 32.1 | element 9 |
| 18 | 26.71 | 8.39 | 1.63930 / 44.9 | element 10 |
| 19 | -71.592 | 0.15 | air |  |
| 20 | 38.018 | 5.77 | 1.85026 / 32.3 | element 11 |
| 21 | -55.937 | 1.5 | 1.80100 / 35.0 | element 12 |
| 22 | 26.503 | 4.75 | air |  |
| 23 | -48.399 | 1.5 | 1.88300 / 40.8 | element 13 |
| 24 | 228.324 | 6.63 | air |  |
| 25 | 83.174 | 6.04 | 1.59270 / 35.3 | element 14 |
| 26 | -31.669 | 3.04 | 1.88300 / 40.8 | element 15 |
| 27 | -65.343 | 87.15 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.49172 |
| 1 | 0.5876 | N01 | 0.010318 |
| 1 | 0.5876 | N02 | -3.2395e-05 |
| 1 | 0.4358 | N00 | 1.50249 |
| 1 | 0.4358 | N01 | 0.012551 |
| 1 | 0.4358 | N02 | -4.6717e-05 |
| 1 | 0.4861 | N00 | 1.49774 |
| 1 | 0.4861 | N01 | 0.011318 |
| 1 | 0.4861 | N02 | -3.8498e-05 |
| 1 | 0.5461 | N00 | 1.49376 |
| 1 | 0.5461 | N01 | 0.010611 |
| 1 | 0.5461 | N02 | -3.4128e-05 |
| 1 | 0.6563 | N00 | 1.48918 |
| 1 | 0.6563 | N01 | 0.010001 |
| 1 | 0.6563 | N02 | -3.0568e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 0.441 | printed | Numerical Example 8, table 8 in text.md |
| bf | paraxial image distance |  | 87.15 | mm | 0.15 | printed | Numerical Example 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The patent prints an angle of 3.86 degrees. The half field here follows from the printed image
  height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
