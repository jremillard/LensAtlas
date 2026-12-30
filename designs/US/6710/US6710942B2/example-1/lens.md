# Super wide-angle lens, 20.6 mm, f/1.44, example 1

- lens: US6710942B2/example-1
- source: US6710942B2
- example: Example 1 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 20.6 to 21.252
- f_number: 1.439
- half_field_deg: 47.26
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Super wide-angle lens system and shooting device
using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 20.6 to 21.252 mm
at f/1.439, with a half field of 47.26 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | infinity | 1.439 | 47.26 | 4.78062 | 0.78582 | 37.99456 |
| 2 | 20.787 | 813.8674 | not given | not given | 3.93155 | 1.08299 | 38.54632 |
| 3 | 20.756 | 812.6091 | not given | not given | 4.04436 | 0.96989 | 38.54663 |
| 4 | 20.739 | 811.9113 | not given | not given | 4.10699 | 0.90707 | 38.5468 |
| 5 | 21.252 | 177.189 | not given | not given | 1.46722 | 1.61417 | 40.47947 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.1005 | 2 | 1.804 / 46.58 | element 1 |
| 2 | 23.5 | 0.2 | 1.55307 / 38.73 | element 2 |
| 3 | 18.5837 | 14.8 | air | asphere |
| 4 | 61.9662 | 5 | 1.84666 / 23.78 | element 3 |
| 5 | 519.6648 | d5 | air |  |
| 6 | 86.2206 | 1.7 | 1.7725 / 49.61 | element 4 |
| 7 | 26.07 | 0.05 | 1.55307 / 38.73 | element 5 |
| 8 | 24.7639 | 6.55 | air | asphere |
| 9 | 39.0253 | 8 | 1.48749 / 70.24 | element 6 |
| 10 | -42.1202 | 1.5 | 1.6516 / 58.54 | element 7 |
| 11 | 271.4842 | 0.1 | air |  |
| 12 | 33.8661 | 7.15 | 1.8061 / 40.94 | element 8 |
| 13 | -106.4412 | 0.1 | air |  |
| 14 | 58.4075 | 2 | 1.48749 / 70.24 | element 9 |
| 15 | 38.8724 | 5.5 | air |  |
| 16 | infinity | 7 | air | stop |
| 17 | -22.1157 | 1.5 | 1.84666 / 23.78 | element 10 |
| 18 | 42.2974 | 5.5 | 1.740144 / 49.18 | element 11 |
| 19 | -49.5614 | 0.1 | air | asphere |
| 20 | 2239.142 | 5 | 1.7725 / 49.61 | element 12 |
| 21 | -43.8031 | d21 | air |  |
| 22 | -95.5595 | 5.5 | 1.7725 / 49.61 | element 13 |
| 23 | -28.3706 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.5445 | -1.2897E-06 | -3.55915E-06 | 0 | 1.16553E-08 | 0 | -4.93137E-11 | 7.22449E-14 | -2.289E-17 | -5.8611E-20 |
| 8 | -0.2939 | 1.6426E-05 | -2.85728E-06 | 8.6437E-08 | 3.28704E-09 | 7.7911E-11 | -5.94481E-11 | 8.51567E-14 | -2.1538E-17 | 0 |
| 19 | 3.592 | 0 | 2.25914E-05 | 0 | 2.95104E-08 | 0 | -3.04872E-11 | 1.92279E-14 | -5.8286E-17 | 2.1866E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.99456 | mm | 0.1236 | printed | Example 1 in text.md |
| m_2 | magnification | position 2 | -0.025 |  | 0.0002 | printed | Example 1 in text.md |
| image_2 | image distance | position 2 | 38.54646 | mm | 0.01 | printed | Example 1 in text.md |
| m_3 | magnification | position 3 | -0.025 |  | 0.0002 | printed | Example 1 in text.md |
| image_3 | image distance | position 3 | 38.54676 | mm | 0.01 | printed | Example 1 in text.md |
| m_4 | magnification | position 4 | -0.025 |  | 0.0002 | printed | Example 1 in text.md |
| image_4 | image distance | position 4 | 38.54694 | mm | 0.01 | printed | Example 1 in text.md |
| m_5 | magnification | position 5 | -0.10961 |  | 0.0002 | printed | Example 1 in text.md |
| image_5 | image distance | position 5 | 40.47961 | mm | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The specification line says F0 = 20.62 mm, the table of distances 20.6 mm.
- Five settings of the focus: a distant object, three settings at the magnification -0.025 with
  different ratios of movement of the front and rear lens group, and the nearest one.
- The patent writes kappa = 1 + K; the table here gives K = kappa - 1. The aspheric terms C3, C5 and
  C7 are odd powers of the height.
- The first two lenses carry a thin layer of resin (1.55307) with the aspheric surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
