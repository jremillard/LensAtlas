# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 6

- lens: US6775071B1/embodiment-6
- source: US6775071B1
- example: Embodiment 6, numerical data 6 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 78.757 to 219.82
- f_number: 3.5 to 3.516
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
78.757 to 219.82 mm at f/3.5 to 3.516. The table gives 3 positions.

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
| 1 | 78.757 | 50 | 3.5 | 68.668 | 65.281 | 3 | 2.77 | 20.686 | 0.002812795 |
| 2 | 122.83 | 50 | 3.511 | 51.352 | 56.35 | 32.024 | 2.825 | 17.854 | 0.003852043 |
| 3 | 219.82 | 50 | 3.516 | 36.703 | 50.311 | 53.396 | 3.398 | 16.597 | 0.004228025 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 361.325 | 12 | 1.48915 / 70.04 | element 1 |
| 3 | -65.319 | 0.3 | air |  |
| 4 | -90.3503 | 8 | 1.61639 / 44.15 | element 2 |
| 5 | 45.5593 | 11.355 | air |  |
| 6 | 65.7955 | 12 | 1.43985 / 94.53 | element 3 |
| 7 | -101.4028 | d7 | air |  |
| 8 | 113.0032 | 7 | 1.61639 / 44.15 | element 4 |
| 9 | 53.1618 | 7.854 | air |  |
| 10 | 84.6315 | 8.348 | 1.43985 / 94.53 | element 5 |
| 11 | -82.9242 | 2.346 | air |  |
| 12 | -51.6817 | 6.901 | 1.61639 / 44.15 | element 6 |
| 13 | -78.9538 | 0.3 | air |  |
| 14 | -746.1406 | 7.363 | 1.43985 / 94.53 | element 7 |
| 15 | -54.9986 | d15 | air |  |
| 16 | 40.2152 | 4.672 | 1.69417 / 30.83 | element 8 |
| 17 | 202.9669 | 0.3 | air |  |
| 18 | 25.2156 | 9.337 | 1.72538 / 34.47 | element 9 |
| 19 | 20.5989 | 1.486 | air |  |
| 20 | 47.229 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 17.1952 | d21 | air |  |
| 22 | infinity | 8.09 | air | stop |
| 23 | -31.8155 | 12 | 1.61669 / 44.02 | element 11 |
| 24 | 23.4115 | 6.316 | 1.48915 / 70.04 | element 12 |
| 25 | -23.1015 | 1.525 | air |  |
| 26 | -17.3296 | 0.137 | 1.61639 / 44.15 | element 13 |
| 27 | 121.5936 | 4.365 | air |  |
| 28 | 236.9154 | 8.477 | 1.43985 / 94.53 | element 14 |
| 29 | -20.8758 | 0.3 | air |  |
| 30 | 78.3373 | 5.274 | 1.43985 / 94.53 | element 15 |
| 31 | -103.6059 | 0.983 | air |  |
| 32 | 81.5041 | 5.879 | 1.43985 / 94.53 | element 16 |
| 33 | -103.9512 | d33 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 6 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 6 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 6 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
