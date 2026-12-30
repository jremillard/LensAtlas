# Mirror telephoto lens, 11 elements, 408.04 mm, f/5

- lens: US12560779B2/example-2
- source: US12560779B2
- example: Example 2, in text.md
- type: mirror telephoto lens
- elements: 11
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 408.04
- f_number: 5
- half_field_deg: 3.04
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens by Canon from a patent on mirror telephoto lenses. It has 11 elements. The
focal length is 408.04 mm at f/5, with a half field of 3.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.04 degrees.
- Image: surface 21, plane.

| position | focal length | object distance | d12 | d16 |
|---|---|---|---|---|
| 1 | 408.04 | infinity | 13.84 | 46.31 |
| 2 | not given | 2810.83 | 37.02 | 23.19 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 556.718 | 6.72 | 1.48749 / 70.2 | element 1 |
| 2 | sphere | -3701.868 | 54.85 | air |  |
| 3 | sphere | -157.006 | 8 | 1.48749 / 70.2 | element 2 |
| 4 | sphere | -221.723 | -8 | mirror | element 3 |
| 5 | sphere | -157.006 | -46.52 | air |  |
| 6 | sphere | -129.814 | -3.5 | 1.51633 / 64.1 | element 4 |
| 7 | sphere | -165.738 | 3.5 | mirror | element 5 |
| 8 | sphere | -129.814 | 36.29 | air |  |
| 9 | sphere | 37.612 | 3.51 | 1.48749 / 70.2 | element 6 |
| 10 | sphere | 80.984 | 0.26 | air |  |
| 11 | sphere | 30.337 | 2.49 | 1.80518 / 25.4 | element 7 |
| 12 | sphere | 25.645 | d12 | air |  |
| 13 | sphere | -187.587 | 2 | 1.72916 / 54.7 | element 8 |
| 14 | sphere | 71.979 | 2.81 | air |  |
| 15 | sphere | -118.528 | 2.07 | 1.84666 / 23.8 | element 9 |
| 16 | sphere | -69.665 | d16 | air |  |
| 17 | sphere | -178.895 | 5.11 | 1.51823 / 58.9 | element 10 |
| 18 | sphere | -40.203 | 9.87 | air |  |
| 19 | sphere | -37.624 | 1.9 | 1.7725 / 49.6 | element 11 |
| 20 | sphere | -85.338 | 47.69 | air | to the image |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 408.04 | mm | 1.63 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 47.69 | mm | 0.2 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed. The table prints an
  object distance of -3000 mm. The light is focused on the image plane if that is counted from the
  image plane, so the overall length was taken off.
- The table was read by an AI from the text of the patent and traced before it was taken.
