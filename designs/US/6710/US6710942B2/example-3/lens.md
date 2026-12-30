# Super wide-angle lens, 20.6 mm, f/1.44, example 3

- lens: US6710942B2/example-3
- source: US6710942B2
- example: Example 3 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 20.6 to 21.228
- f_number: 1.437
- half_field_deg: 47.225
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Super wide-angle lens system and shooting device
using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 20.6 to 21.228 mm
at f/1.437, with a half field of 47.225 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 20.6 | infinity | 1.437 | 47.225 | 4.06995 | 0.81269 | 37.25891 |
| 2 | 21.043 | 824.8475 | not given | not given | 2.0935 | 2.1962 | 37.85194 |
| 3 | 20.873 | 817.8938 | not given | not given | 2.80176 | 1.5102 | 37.8297 |
| 4 | 20.841 | 816.5739 | not given | not given | 2.93687 | 1.37923 | 37.82555 |
| 5 | 21.228 | 350.1085 | not given | not given | 1.07458 | 2.46014 | 38.60693 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.837 | 2 | 1.804 / 46.58 | element 1 |
| 2 | 24.7 | 0.2 | 1.55307 / 38.73 | element 2 |
| 3 | 18.6516 | 17.3 | air | asphere |
| 4 | 38.6123 | 4 | 1.84666 / 23.78 | element 3 |
| 5 | 80.5429 | d5 | air |  |
| 6 | 123.5009 | 1.7 | 1.7725 / 49.61 | element 4 |
| 7 | 29 | 0.1 | 1.55307 / 38.73 | element 5 |
| 8 | 28.7241 | 4.65 | air | asphere |
| 9 | infinity | 2 | air |  |
| 10 | 52.7728 | 6 | 1.603001 / 65.42 | element 6 |
| 11 | -35.9197 | 1 | 1.651599 / 58.5 | element 7 |
| 12 | 278.4907 | 0.1 | air |  |
| 13 | 38.5522 | 7.45 | 1.834 / 37.35 | element 8 |
| 14 | -163.8707 | 0.1 | air |  |
| 15 | 81.9485 | 3 | 1.48749 / 70.24 | element 9 |
| 16 | 42.7705 | 3.85 | air |  |
| 17 | infinity | 7 | air | stop |
| 18 | -34.7197 | 1.5 | 1.84666 / 23.78 | element 10 |
| 19 | 33.2411 | 7 | 1.748099 / 52.3 | element 11 |
| 20 | -45.7479 | 0.1 | air | asphere |
| 21 | 263.2851 | 3 | 1.748099 / 52.3 | element 12 |
| 22 | -180.0589 | d22 | air |  |
| 23 | -160.9083 | 5.7 | 1.748099 / 52.3 | element 13 |
| 24 | -28.262 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.5685 | -3.0106E-05 | -4.6479E-06 | 0 | 6.8034E-09 | 0 | -5.5751E-11 | 7.7818E-14 | -2.5455E-17 | -5.8611E-20 |
| 8 | 0.0819 | 5.0177E-05 | -5.3181E-08 | 2.1734E-07 | 5.9036E-09 | 4.695E-10 | -5.2206E-11 | 9.1362E-14 | -2.1538E-17 | 0 |
| 20 | 4.9407 | 0 | 1.9329E-05 | 0 | 4.2357E-08 | 0 | -1.2501E-11 | -3.0992E-14 | 9.6159E-17 | 1.2212E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.25891 | mm | 0.1236 | printed | Example 3 in text.md |
| m_2 | magnification | position 2 | -0.025 |  | 0.0002 | printed | Example 3 in text.md |
| image_2 | image distance | position 2 | 37.85185 | mm | 0.01 | printed | Example 3 in text.md |
| m_3 | magnification | position 3 | -0.025 |  | 0.0002 | printed | Example 3 in text.md |
| image_3 | image distance | position 3 | 37.8296 | mm | 0.01 | printed | Example 3 in text.md |
| m_4 | magnification | position 4 | -0.025 |  | 0.0002 | printed | Example 3 in text.md |
| image_4 | image distance | position 4 | 37.82545 | mm | 0.01 | printed | Example 3 in text.md |
| m_5 | magnification | position 5 | -0.0579 |  | 0.0002 | printed | Example 3 in text.md |
| image_5 | image distance | position 5 | 38.60683 | mm | 0.01 | printed | Example 3 in text.md |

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
