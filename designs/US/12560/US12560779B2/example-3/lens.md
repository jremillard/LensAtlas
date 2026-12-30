# Mirror telephoto lens, 13 elements, 290.25 mm, f/2.31

- lens: US12560779B2/example-3
- source: US12560779B2
- example: Example 3, in text.md
- type: mirror telephoto lens
- elements: 13
- surfaces: sphere, mirror
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 290.25
- f_number: 2.31
- half_field_deg: 4.26
- wavelength_um: 0.5876
- reading: AI

## Description

A mirror telephoto lens by Canon from a patent on mirror telephoto lenses. It has 13 elements. The
focal length is 290.25 mm at f/2.31, with a half field of 4.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.26 degrees.
- Image: surface 23, plane.

| position | focal length | object distance | d12 | d15 |
|---|---|---|---|---|
| 1 | 290.25 | infinity | 4.39 | 24.57 |
| 2 | not given | 2797.07 | 24.84 | 4.12 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 241.332 | 9.86 | 1.51633 / 64.1 | element 1 |
| 2 | sphere | 437.456 | 62.27 | air |  |
| 3 | sphere | -193.477 | 8 | 1.65844 / 50.9 | element 2 |
| 4 | sphere | -280.017 | -8 | mirror | element 3 |
| 5 | sphere | -193.477 | -54.54 | air |  |
| 6 | sphere | -283.331 | 33.13 | mirror | element 4 |
| 7 | sphere | 75.91 | 10.95 | 1.6228 / 57 | element 5 |
| 8 | sphere | -319.014 | 4.21 | air |  |
| 9 | sphere | 79.12 | 6.77 | 1.7936 / 37.1 | element 6 |
| 10 | sphere | 369.318 | 2.32 | air |  |
| 11 | sphere | -406.179 | 2.5 | 1.91082 / 35.3 | element 7 |
| 12 | sphere | 64.547 | d12 | air |  |
| 13 | sphere | 148.537 | 1.99 | 1.7725 / 49.6 | element 8 |
| 14 | sphere | 32.155 | 4.34 | 1.80518 / 25.4 | element 9 |
| 15 | sphere | 48.512 | d15 | air |  |
| 16 | sphere | 78.723 | 7.06 | 1.7432 / 49.3 | element 10 |
| 17 | sphere | -64.937 | 2.5 | 1.7495 / 35.3 | element 11 |
| 18 | sphere | 226.899 | 12.05 | air |  |
| 19 | sphere | -152.744 | 4.23 | 1.48749 / 70.2 | element 12 |
| 20 | sphere | -63.548 | 1 | air |  |
| 21 | sphere | -101.205 | 3.01 | 1.85026 / 32.3 | element 13 |
| 22 | sphere | -163.84 | 60.33 | air | to the image |
| 23 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 290.25 | mm | 1.16 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 60.33 | mm | 0.2 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 2 is the setting for a near object. Its focal length is not printed. The table prints an
  object distance of -3000 mm. The light is focused on the image plane if that is counted from the
  image plane, so the overall length was taken off.
- The table was read by an AI from the text of the patent and traced before it was taken.
