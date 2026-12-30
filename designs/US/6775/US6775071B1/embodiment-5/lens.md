# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 5

- lens: US6775071B1/embodiment-5
- source: US6775071B1
- example: Embodiment 5, numerical data 5 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -1208.1 to 969.66
- f_number: 3.5
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
-1208.1 to 969.66 mm at f/3.5. The table gives 3 positions.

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

| position | focal length | object distance | F-number | d1 | d7 | d15 | d21 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 322.31 | 50 | 3.5 | 42.96 | 105.48 | 3 | 2.679 | 0.00568174 |
| 2 | 969.66 | 50 | 3.5 | 38.372 | 70.527 | 40.551 | 4.67 | 0.00723658 |
| 3 | -1208.1 | 50 | 3.5 | 47.817 | 33.769 | 66.211 | 6.322 | 0.01061802 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 53.6678 | 7.85 | 1.48915 / 70.04 | element 1 |
| 3 | infinity | 0.3 | air |  |
| 4 | 74.4381 | 6 | 1.61639 / 44.15 | element 2 |
| 5 | 34.5362 | 8.043 | air |  |
| 6 | 39.1043 | 4.857 | 1.43985 / 94.53 | element 3 |
| 7 | 52.1576 | d7 | air |  |
| 8 | 149.054 | 6 | 1.61639 / 44.15 | element 4 |
| 9 | 50.6084 | 6.908 | air |  |
| 10 | 78.4447 | 9.096 | 1.43985 / 94.53 | element 5 |
| 11 | -67.1214 | 1.239 | air |  |
| 12 | -55.5198 | 7 | 1.61639 / 44.15 | element 6 |
| 13 | -130.4767 | 17.549 | air |  |
| 14 | 526.4312 | 10.495 | 1.43985 / 94.53 | element 7 |
| 15 | -60.7655 | d15 | air |  |
| 16 | 42.8799 | 4.607 | 1.69417 / 30.83 | element 8 |
| 17 | 241.5957 | 0.3 | air |  |
| 18 | 24.0062 | 9.266 | 1.72538 / 34.47 | element 9 |
| 19 | 20.063 | 1.423 | air |  |
| 20 | 37.0493 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 16.8163 | d21 | air |  |
| 22 | infinity | 3.685 | air | stop |
| 23 | -27.7248 | 2 | 1.61669 / 44.02 | element 11 |
| 24 | 25.1231 | 5.991 | 1.48915 / 70.04 | element 12 |
| 25 | -18.8837 | 4.943 | air |  |
| 26 | -14.1386 | 0.553 | 1.61639 / 44.15 | element 13 |
| 27 | 103.4372 | 4.61 | air |  |
| 28 | 946.2142 | 8.426 | 1.43985 / 94.53 | element 14 |
| 29 | -18.1453 | 0.3 | air |  |
| 30 | 79.1515 | 7.21 | 1.43985 / 94.53 | element 15 |
| 31 | -65.2376 | 5.64 | air |  |
| 32 | 63.029 | 6.581 | 1.43985 / 94.53 | element 16 |
| 33 | -291.4522 | 19.405 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 5 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 5 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 5 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
