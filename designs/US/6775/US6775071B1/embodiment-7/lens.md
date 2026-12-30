# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 7

- lens: US6775071B1/embodiment-7
- source: US6775071B1
- example: Embodiment 7, numerical data 7 in text.md
- type: finite-distance zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -516.47 to 1774.7
- f_number: 3.5 to 3.556
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 20 elements with spherical surfaces only. The focal length is
-516.47 to 1774.7 mm at f/3.5 to 3.556. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.783.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d11 | d19 | d26 | d37 | d41 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 326.02 | 51 | 3.5 | 32.142 | 58.194 | 3 | 3.34 | 23.777 | 0.003824083 |
| 2 | 1774.7 | 51 | 3.517 | 28.009 | 27.683 | 39.963 | 5.44 | 19.357 | 0.00501207 |
| 3 | -516.47 | 51 | 3.556 | 24.962 | 8.473 | 64.634 | 7.048 | 15.336 | 0.00548923 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.26 | 1.51825 / 63.93 | element 1 |
| 2 | infinity | 2.74 | air |  |
| 3 | infinity | 35 | air |  |
| 4 | infinity | 60 | 1.51825 / 63.93 | element 2 |
| 5 | infinity | d5 | air |  |
| 6 | 206.3131 | 6.508 | 1.48915 / 70.04 | element 3 |
| 7 | -156.0897 | 15.114 | air |  |
| 8 | 130.1657 | 8 | 1.61639 / 44.15 | element 4 |
| 9 | 61.383 | 1.693 | air |  |
| 10 | 80.872 | 12 | 1.43985 / 94.53 | element 5 |
| 11 | 232.898 | d11 | air |  |
| 12 | 672.762 | 6.836 | 1.61639 / 44.15 | element 6 |
| 13 | 82.8549 | 2.818 | air |  |
| 14 | 110.5678 | 9.282 | 1.43985 / 94.53 | element 7 |
| 15 | -65.4332 | 0.3 | air |  |
| 16 | -67.0268 | 6.107 | 1.61639 / 44.15 | element 8 |
| 17 | -156.9702 | 50.171 | air |  |
| 18 | 160.2358 | 10.874 | 1.43985 / 94.53 | element 9 |
| 19 | -98.7058 | d19 | air |  |
| 20 | 37.4259 | 5.034 | 1.69417 / 30.83 | element 10 |
| 21 | 212.9113 | 0.3 | air |  |
| 22 | 22.9775 | 8.363 | 1.72538 / 34.47 | element 11 |
| 23 | 18.2286 | 1.827 | air |  |
| 24 | 101.2051 | 2.247 | 1.72538 / 34.47 | element 12 |
| 25 | 17.6992 | 2.554 | air |  |
| 26 | infinity | d26 | air | stop |
| 27 | -55.3149 | 2.589 | 1.61669 / 44.02 | element 13 |
| 28 | 20.3875 | 11.136 | 1.48915 / 70.04 | element 14 |
| 29 | -22.7793 | 2.967 | air |  |
| 30 | -17.407 | 2.255 | 1.61639 / 44.15 | element 15 |
| 31 | 660 | 5.164 | air |  |
| 32 | -361.4116 | 9.28 | 1.43985 / 94.53 | element 16 |
| 33 | -21.6618 | 0.3 | air |  |
| 34 | 57.4166 | 5.104 | 1.43985 / 94.53 | element 17 |
| 35 | -177.5066 | 0.35 | air |  |
| 36 | 61.7155 | 4.849 | 1.43985 / 94.53 | element 18 |
| 37 | -672.762 | d37 | air |  |
| 38 | infinity | 33 | 1.61173 / 46.3 | element 19 |
| 39 | infinity | 13.2 | 1.51825 / 63.93 | element 20 |
| 40 | infinity | 0.5 | air |  |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 7 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 7 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 7 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
