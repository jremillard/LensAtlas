# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 9

- lens: US6775071B1/embodiment-9
- source: US6775071B1
- example: Embodiment 9, numerical data 9 in text.md
- type: finite-distance zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 80.429 to 258.1
- f_number: 3.5 to 3.839
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 19 elements with spherical surfaces only. The focal length is
80.429 to 258.1 mm at f/3.5 to 3.839. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.783.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d2 | d8 | d18 | d25 | d37 | d41 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 80.429 | 21 | 3.5 | 131.948 | 3 | 3.338 | 6.47 | 16.892 | 0.001213895 |
| 2 | 131.44 | 21 | 3.725 | 109.433 | 7.576 | 20.375 | 11.057 | 13.207 | 0.001550452 |
| 3 | 258.1 | 21 | 3.839 | 66.283 | 32.565 | 31.678 | 13.774 | 17.349 | 0.001134617 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 26.161 | air |  |
| 2 | infinity | d2 | air |  |
| 3 | -153.301 | 12 | 1.48915 / 70.04 | element 1 |
| 4 | -56.0044 | 6.782 | air |  |
| 5 | -42.5771 | 8 | 1.61639 / 44.15 | element 2 |
| 6 | -173.4981 | 15.255 | air |  |
| 7 | -454.5776 | 12 | 1.43985 / 94.53 | element 3 |
| 8 | -54.245 | d8 | air |  |
| 9 | 74.1238 | 7 | 1.61639 / 44.15 | element 4 |
| 10 | 47.962 | 0.782 | air |  |
| 11 | 50.6461 | 6.639 | 1.43985 / 94.53 | element 5 |
| 12 | -395.4325 | 2.526 | air |  |
| 13 | -67.473 | 6 | 1.61639 / 44.15 | element 6 |
| 14 | -489.0704 | 0.3 | air |  |
| 15 | 162.7339 | 5.252 | 1.43985 / 94.53 | element 7 |
| 16 | -122.6735 | 0.3 | air |  |
| 17 | 377.7299 | 4.142 | 1.43985 / 94.53 | element 8 |
| 18 | -202.1041 | d18 | air |  |
| 19 | 108.3047 | 4.106 | 1.67765 / 31.84 | element 9 |
| 20 | -192.0405 | 0.454 | air |  |
| 21 | 25.9085 | 9.623 | 1.83945 / 42.47 | element 10 |
| 22 | 24.8614 | 2.939 | air |  |
| 23 | 50.8391 | 2 | 1.83945 / 42.47 | element 11 |
| 24 | 18.5107 | 3.223 | air |  |
| 25 | infinity | d25 | air | stop |
| 26 | -23.8975 | 8.198 | 1.61639 / 44.15 | element 12 |
| 27 | -142.2318 | 1.569 | air |  |
| 28 | -27.6769 | 12 | 1.43985 / 94.53 | element 13 |
| 29 | -15.4629 | 0.617 | air |  |
| 30 | -15.4255 | 2 | 1.61639 / 44.15 | element 14 |
| 31 | -32.9175 | 0.3 | air |  |
| 32 | -193.4359 | 5.561 | 1.43985 / 94.53 | element 15 |
| 33 | -30.6965 | 0.3 | air |  |
| 34 | 190.3831 | 4.818 | 1.43985 / 94.53 | element 16 |
| 35 | -61.6979 | 0.3 | air |  |
| 36 | 63.1906 | 4.652 | 1.43985 / 94.53 | element 17 |
| 37 | -264.7349 | d37 | air |  |
| 38 | infinity | 33 | 1.61173 / 46.3 | element 18 |
| 39 | infinity | 13.2 | 1.51825 / 63.93 | element 19 |
| 40 | infinity | 0.5 | air |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 9 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 9 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 9 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 31 is printed as -31.9175 in both patents and was read as -32.9175. With it
  the three magnifications follow to 0.01 % and the image lies on the printed plane at all
  positions. With the printed number the image lies 1.2 to 1.3 mm in front of it and the
  magnifications are 2 % too small.
- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
