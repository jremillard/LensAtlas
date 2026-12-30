# Mirror telephoto lens, 12 elements, 298.89 mm, f/2.28

- lens: US12560779B2/example-1
- source: US12560779B2
- example: Example 1, in text.md
- type: mirror telephoto lens
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 298.89
- f_number: 2.28
- half_field_deg: 4.14
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens by Canon from a patent on mirror telephoto lenses. It has 12 elements. The
focal length is 298.89 mm at f/2.28, with a half field of 4.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.14 degrees.
- Image: surface 23, plane.

| position | focal length | object distance | d14 | d18 |
|---|---|---|---|---|
| 1 | 298.89 | infinity | 1.83 | 28.73 |
| 2 | not given | 2822.8 | 28.6 | 1.97 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 291.972 | 11.41 | 1.59349 / 67 | element 1 |
| 2 | sphere | 2085.308 | 57.61 | air |  |
| 3 | sphere | -167.951 | 8 | 1.54814 / 45.8 | element 2 |
| 4 | sphere | -260.429 | -8 | mirror | element 3 |
| 5 | sphere | -167.951 | -46.25 | air |  |
| 6 | sphere | -462.691 | -4.65 | 1.9165 / 31.6 | element 4 |
| 7 | sphere | -2591.481 | -1.9 | air |  |
| 8 | sphere | -275.113 | 1.9 | mirror | element 5 |
| 9 | sphere | -2591.481 | 4.65 | 1.9165 / 31.6 | element 6 |
| 10 | sphere | -462.691 | 24.03 | air |  |
| 11 | sphere | 124.843 | 4.35 | 1.53775 / 74.7 | element 7 |
| 12 | sphere | -905.486 | 1.44 | air |  |
| 13 | sphere | -181.246 | 1.84 | 1.883 / 40.8 | element 8 |
| 14 | sphere | 686.432 | d14 | air |  |
| 15 | sphere | 2817.05 | 2 | 1.59522 / 67.7 | element 9 |
| 16 | sphere | 58.565 | 11.61 | air |  |
| 17 | sphere | -687.302 | 2.29 | 1.84666 / 23.8 | element 10 |
| 18 | sphere | -200.292 | d18 | air |  |
| 19 | sphere | 92.36 | 8.33 | 1.51823 / 58.9 | element 11 |
| 20 | sphere | -96.636 | 0.13 | air |  |
| 21 | sphere | -741.544 | 1.91 | 1.9165 / 31.6 | element 12 |
| 22 | sphere | 182.274 | 65.95 | air | to the image |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 298.89 | mm | 1.2 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 65.95 | mm | 0.2 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed. The table prints an
  object distance of -3000 mm. The light is focused on the image plane if that is counted from the
  image plane, so the overall length was taken off.
- The table was read by an AI from the text of the patent and traced before it was taken.
