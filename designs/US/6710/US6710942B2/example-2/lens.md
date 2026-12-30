# Super wide-angle lens, 20.6 mm, f/1.44, example 2

- lens: US6710942B2/example-2
- source: US6710942B2
- example: Example 2 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 20.6 to 21.266
- f_number: 1.44
- half_field_deg: 47.45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nikon Corporation from the patent "Super wide-angle lens system and shooting device
using the same". It has 13 elements and 3 aspheric surfaces. The focal length is 20.6 to 21.266 mm
at f/1.44, with a half field of 47.45 degrees. The table gives 5 positions.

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
| 1 | 20.6 | infinity | 1.44 | 47.45 | 4.09958 | 0.80877 | 38.33575 |
| 2 | 20.88 | 818.5417 | not given | not given | 2.94075 | 1.42295 | 38.88043 |
| 3 | 20.76 | 813.6059 | not given | not given | 3.36377 | 0.99272 | 38.88764 |
| 4 | 20.725 | 812.2084 | not given | not given | 3.48406 | 0.87032 | 38.88975 |
| 5 | 21.266 | 179.3059 | not given | not given | 0.80558 | 1.63227 | 40.80627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.4852 | 2 | 1.804 / 46.58 | element 1 |
| 2 | 23.5 | 0.2 | 1.55307 / 38.73 | element 2 |
| 3 | 18.5981 | 15 | air | asphere |
| 4 | 61.9915 | 5 | 1.84666 / 23.78 | element 3 |
| 5 | 647.4681 | d5 | air |  |
| 6 | 82.0077 | 1.7 | 1.7725 / 49.61 | element 4 |
| 7 | 24.6563 | 0.05 | 1.55307 / 38.73 | element 5 |
| 8 | 23.4135 | 4.8 | air | asphere |
| 9 | 37.0352 | 8 | 1.48749 / 70.24 | element 6 |
| 10 | -39.0615 | 1.5 | 1.6516 / 58.54 | element 7 |
| 11 | 241.0005 | 0.1 | air |  |
| 12 | 32.1851 | 7.4 | 1.8061 / 40.94 | element 8 |
| 13 | -98.2972 | 0.1 | air |  |
| 14 | 56.0008 | 2 | 1.48749 / 70.24 | element 9 |
| 15 | 36.1865 | 5.5 | air |  |
| 16 | infinity | 7 | air | stop |
| 17 | -21.3184 | 1.5 | 1.84666 / 23.78 | element 10 |
| 18 | 37.287 | 6 | 1.740144 / 49.18 | element 11 |
| 19 | -47.2671 | 0.1 | air | asphere |
| 20 | 786.4409 | 4.5 | 1.7725 / 49.61 | element 12 |
| 21 | -40.9659 | d21 | air |  |
| 22 | -87.3711 | 5 | 1.796681 / 45.37 | element 13 |
| 23 | -29.1892 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -0.552 | -2.5819E-05 | -3.72434E-06 | 0 | 1.00676E-08 | 0 | -5.03834E-11 | 7.21922E-14 | -2.3465E-17 | -5.8611E-20 |
| 8 | -0.2835 | 2.4258E-05 | -2.68635E-06 | 1.5255E-07 | 3.55057E-09 | 1.5289E-10 | -6.02803E-11 | 7.66974E-14 | -2.1538E-17 | 0 |
| 19 | 3.7133 | 0 | 2.18905E-05 | 0 | 2.96174E-08 | 0 | -2.48536E-11 | 4.13856E-14 | -1.404E-17 | -3.1882E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.6 | mm | 0.0824 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.33575 | mm | 0.1236 | printed | Example 2 in text.md |
| m_2 | magnification | position 2 | -0.025 |  | 0.0002 | printed | Example 2 in text.md |
| image_2 | image distance | position 2 | 38.8804 | mm | 0.01 | printed | Example 2 in text.md |
| m_3 | magnification | position 3 | -0.025 |  | 0.0002 | printed | Example 2 in text.md |
| image_3 | image distance | position 3 | 38.88761 | mm | 0.01 | printed | Example 2 in text.md |
| m_4 | magnification | position 4 | -0.025 |  | 0.0002 | printed | Example 2 in text.md |
| image_4 | image distance | position 4 | 38.88972 | mm | 0.01 | printed | Example 2 in text.md |
| m_5 | magnification | position 5 | -0.10897 |  | 0.0002 | printed | Example 2 in text.md |
| image_5 | image distance | position 5 | 40.80625 | mm | 0.01 | printed | Example 2 in text.md |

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
