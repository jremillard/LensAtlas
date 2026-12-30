# Mirror telephoto lens, 10 elements, 387.15 mm, f/5

- lens: US12560779B2/example-5
- source: US12560779B2
- example: Example 5, in text.md
- type: mirror telephoto lens
- elements: 10
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 387.15
- f_number: 5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens by Canon from a patent on mirror telephoto lenses. It has 10 elements. The
focal length is 387.15 mm at f/5, with a half field of 3.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image: surface 18, plane.

| position | focal length | object distance | d10 | d12 |
|---|---|---|---|---|
| 1 | 387.15 | infinity | 1.71 | 29.91 |
| 2 | not given | 2802.16 | 26.59 | 5.03 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 696.779 | 7.98 | 1.48749 / 70.2 | element 1 |
| 2 | sphere | -393.23 | 52.01 | air |  |
| 3 | sphere | -119.528 | 7.98 | 1.45867 / 67.9 | element 2 |
| 4 | sphere | -205.681 | -7.98 | mirror | element 3 |
| 5 | sphere | -119.528 | -38.2 | air |  |
| 6 | sphere | -101.866 | -5.81 | 1.51823 / 58.9 | element 4 |
| 7 | sphere | -178.838 | 5.81 | mirror | element 5 |
| 8 | sphere | -101.866 | 38.2 | air |  |
| 9 | sphere | -119.528 | 7.98 | 1.45867 / 67.9 | element 6 |
| 10 | sphere | -205.681 | d10 | air |  |
| 11 | sphere | 914.008 | 1.99 | 1.59522 / 67.7 | element 7 |
| 12 | sphere | 54.072 | d12 | air |  |
| 13 | sphere | 727.391 | 4.85 | 1.6727 / 32.1 | element 8 |
| 14 | sphere | -44.061 | 1.17 | 1.834 / 37.2 | element 9 |
| 15 | sphere | 148.718 | 6.98 | air |  |
| 16 | sphere | 110.665 | 5.48 | 1.58913 / 61.1 | element 10 |
| 17 | sphere | -78.286 | 77.79 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 387.15 | mm | 1.55 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 77.79 | mm | 0.2 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed. The table prints an
  object distance of -3000 mm. The light is focused on the image plane if that is counted from the
  image plane, so the overall length was taken off.
- The table was read by an AI from the text of the patent and traced before it was taken.
