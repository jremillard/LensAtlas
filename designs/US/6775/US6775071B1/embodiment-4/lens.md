# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 4

- lens: US6775071B1/embodiment-4
- source: US6775071B1
- example: Embodiment 4, numerical data 4 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -1423.1 to 703.89
- f_number: 3.5 to 3.414
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
-1423.1 to 703.89 mm at f/3.5 to 3.414. The table gives 3 positions.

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

| position | focal length | object distance | F-number | d1 | d7 | d15 | d21 | d33 | d37 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 288.43 | 50 | 3.5 | 38.765 | 117.344 | 3 | 2.614 | 21.66 | -0.0001104905 |
| 2 | 703.89 | 50 | 3.479 | 44.451 | 81.41 | 34.932 | 3.787 | 18.803 | 9.83533e-05 |
| 3 | -1423.1 | 50 | 3.414 | 53.283 | 52.958 | 56.369 | 5.228 | 15.544 | 0.0001541599 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 107.856 | 7.337 | 1.48915 / 70.04 | element 1 |
| 3 | -119.7849 | 3.971 | air |  |
| 4 | 454.1088 | 7.857 | 1.61639 / 44.15 | element 2 |
| 5 | 49.9355 | 12.309 | air |  |
| 6 | 64.2291 | 6.018 | 1.43985 / 94.53 | element 3 |
| 7 | 300.8668 | d7 | air |  |
| 8 | 126.3256 | 6 | 1.61639 / 44.15 | element 4 |
| 9 | 56.4062 | 6.775 | air |  |
| 10 | 81.4055 | 8.793 | 1.43985 / 94.53 | element 5 |
| 11 | -83.1434 | 1.494 | air |  |
| 12 | -63.8486 | 7 | 1.61639 / 44.15 | element 6 |
| 13 | -133.7944 | 15.757 | air |  |
| 14 | 330.3809 | 7.64 | 1.43985 / 94.53 | element 7 |
| 15 | -69.3107 | d15 | air |  |
| 16 | 40.1299 | 4.652 | 1.69417 / 30.83 | element 8 |
| 17 | 187.3566 | 0.3 | air |  |
| 18 | 24.6796 | 9.359 | 1.72538 / 34.47 | element 9 |
| 19 | 20.3802 | 1.377 | air |  |
| 20 | 39.2697 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 16.0804 | d21 | air |  |
| 22 | infinity | 3.575 | air | stop |
| 23 | -30.0984 | 2 | 1.61669 / 44.02 | element 11 |
| 24 | 23.9795 | 8.757 | 1.48915 / 70.04 | element 12 |
| 25 | -18.9682 | 3.837 | air |  |
| 26 | -14.1963 | 0.817 | 1.61639 / 44.15 | element 13 |
| 27 | 101.4717 | 4.565 | air |  |
| 28 | 1012.5847 | 8.419 | 1.43985 / 94.53 | element 14 |
| 29 | -18.1103 | 0.629 | air |  |
| 30 | 69.9749 | 4.88 | 1.43985 / 94.53 | element 15 |
| 31 | -123.8898 | 0.928 | air |  |
| 32 | 61.1846 | 4.997 | 1.43985 / 94.53 | element 16 |
| 33 | -136.6736 | d33 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 4 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 4 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 4 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 18 is printed as 9.539; the sister patent US6822806B2 prints 9.359. With
  9.359 the magnifications and the fixed image follow exactly.
- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
