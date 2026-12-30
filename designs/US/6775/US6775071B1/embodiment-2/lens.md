# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 2

- lens: US6775071B1/embodiment-2
- source: US6775071B1
- example: Embodiment 2, numerical data 2 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -518.52 to 1547.7
- f_number: 3.5 to 3.646
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
-518.52 to 1547.7 mm at f/3.5 to 3.646. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 22.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.783.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d1 | d7 | d15 | d22 | d33 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 289.65 | 50 | 3.5 | 43.904 | 110.381 | 3.089 | 3.559 | 20.639 | 0.0009601315 |
| 2 | 1547.7 | 50 | 3.56 | 39.311 | 79.183 | 38.88 | 5.25 | 18.949 | 0.0006189355 |
| 3 | -518.52 | 50 | 3.646 | 43.788 | 50.95 | 62.637 | 7.195 | 17.003 | 0.001642075 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 172.4277 | 6.648 | 1.48915 / 70.04 | element 1 |
| 3 | -112.2625 | 7.313 | air |  |
| 4 | 1492.6672 | 7.985 | 1.61639 / 44.15 | element 2 |
| 5 | 62.4069 | 12.125 | air |  |
| 6 | 79.8565 | 9.415 | 1.43985 / 94.53 | element 3 |
| 7 | -1585.7009 | d7 | air |  |
| 8 | 151.8708 | 6 | 1.61639 / 44.15 | element 4 |
| 9 | 64.4718 | 5.384 | air |  |
| 10 | 86.7203 | 8.163 | 1.43985 / 94.53 | element 5 |
| 11 | -80.8037 | 1.049 | air |  |
| 12 | -68.7719 | 6.41 | 1.61639 / 44.15 | element 6 |
| 13 | -178.727 | 16.603 | air |  |
| 14 | 219.0646 | 6.722 | 1.43985 / 94.53 | element 7 |
| 15 | -81.1984 | d15 | air |  |
| 16 | 40.1465 | 4.375 | 1.69417 / 30.83 | element 8 |
| 17 | 229.4681 | 0.3 | air |  |
| 18 | 24.8118 | 9.366 | 1.72538 / 34.47 | element 9 |
| 19 | 21.1952 | 1.169 | air |  |
| 20 | 40.9998 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 15.9793 | 2.555 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | -29.1565 | 2 | 1.61669 / 44.02 | element 11 |
| 24 | 23.6864 | 7.373 | 1.48915 / 70.04 | element 12 |
| 25 | -18.0561 | 3.435 | air |  |
| 26 | -13.7966 | 1.355 | 1.61639 / 44.15 | element 13 |
| 27 | 84.7189 | 4.778 | air |  |
| 28 | 547.3608 | 8.544 | 1.43985 / 94.53 | element 14 |
| 29 | -18.0837 | 0.3 | air |  |
| 30 | 70.0296 | 5.063 | 1.43985 / 94.53 | element 15 |
| 31 | -93.9274 | 0.388 | air |  |
| 32 | 58.372 | 4.869 | 1.43985 / 94.53 | element 16 |
| 33 | -203.9907 | d33 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 2 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 2 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 2 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
