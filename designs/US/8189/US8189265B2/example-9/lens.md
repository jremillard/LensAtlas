# Telephoto lens with gradient glass, 15 elements, 294.01 mm, f/4.01

- lens: US8189265B2/example-9
- source: US8189265B2
- example: Numerical Example 9, table 9, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass, axial gradient index
- configurations: 1
- object: infinity
- focal_length_mm: 294.01
- f_number: 4.01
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
| 1 | 194.187 | 9.42 | 1.48700 / 70.4 | element 1 |
| 2 | -136.073 | 2.5 | gradient |  |
| 3 | -136.073 | 0.15 | air |  |
| 4 | 122.373 | 6.47 | 1.48700 / 70.4 | element 3 |
| 5 | 5488.945 | 3.73 | air |  |
| 6 | -160.312 | 3.4 | 1.86782 / 42.1 | element 4 |
| 7 | 1072.228 | 20.89 | air |  |
| 8 | 68.432 | 10 | 1.48700 / 70.4 | element 5 |
| 9 | 3376.375 | 6.95 | air |  |
| 10 | 59.172 | 3.81 | 1.61030 / 36.2 | element 6 |
| 11 | 42.057 | 9.78 | air |  |
| 12 | infinity | 0 | air | stop |
| 13 | infinity | 4 | air |  |
| 14 | 390.62 | 3.97 | 1.81048 / 24.6 | element 7 |
| 15 | -81.171 | 2 | 1.88500 / 41.0 | element 8 |
| 16 | 81.708 | 21.54 | air |  |
| 17 | 180.339 | 1.6 | 1.67769 / 30.4 | element 9 |
| 18 | 29.357 | 8.4 | 1.62363 / 59.9 | element 10 |
| 19 | -74.633 | 0.6 | air |  |
| 20 | 36.09 | 5.39 | 1.86523 / 29.0 | element 11 |
| 21 | -80.67 | 1.5 | 1.77045 / 40.7 | element 12 |
| 22 | 25.016 | 4.59 | air |  |
| 23 | -62.468 | 1.5 | 1.84013 / 44.2 | element 13 |
| 24 | 90.892 | 6.62 | air |  |
| 25 | 61.999 | 6.43 | 1.55093 / 45.6 | element 14 |
| 26 | -32.05 | 3.41 | 1.88500 / 41.0 | element 15 |
| 27 | -64.132 | 91.21 | air | to the image |

Materials are index / Abbe number.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5876 | N00 | 1.55042 |
| 1 | 0.5876 | N01 | -0.0033711 |
| 1 | 0.5876 | N02 | -3.7894e-06 |
| 1 | 0.4358 | N00 | 1.57195 |
| 1 | 0.4358 | N01 | -0.0045064 |
| 1 | 0.4358 | N02 | -6.7526e-06 |
| 1 | 0.4861 | N00 | 1.56330 |
| 1 | 0.4861 | N01 | -0.0040836 |
| 1 | 0.4861 | N02 | -5.553e-06 |
| 1 | 0.5461 | N00 | 1.55520 |
| 1 | 0.5461 | N01 | -0.0036504 |
| 1 | 0.5461 | N02 | -4.4417e-06 |
| 1 | 0.6563 | N00 | 1.54308 |
| 1 | 0.6563 | N01 | -0.0028944 |
| 1 | 0.6563 | N02 | -2.7936e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294.01 | mm | 0.441 | printed | Numerical Example 9, table 9 in text.md |
| bf | paraxial image distance |  | 91.21 | mm | 0.15 | printed | Numerical Example 9, table 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The rows with "gradient" are calculated with the index at 0.5876 um. The table holds all five
  printed wavelengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
