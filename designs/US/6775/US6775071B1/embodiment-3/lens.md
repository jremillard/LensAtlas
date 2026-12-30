# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 3

- lens: US6775071B1/embodiment-3
- source: US6775071B1
- example: Embodiment 3, numerical data 3 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -476.09 to 3632.5
- f_number: 3.5 to 3.687
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
-476.09 to 3632.5 mm at f/3.5 to 3.687. The table gives 3 positions.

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

| position | focal length | object distance | F-number | d1 | d7 | d15 | d22 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 319.47 | 50 | 3.5 | 50.134 | 107.947 | 3 | 3.638 | 0.002982071 |
| 2 | 3632.5 | 50 | 3.593 | 38.319 | 77.883 | 42.757 | 5.759 | 0.003438885 |
| 3 | -476.09 | 50 | 3.687 | 43.946 | 43.657 | 69.242 | 7.874 | 0.003612297 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 67.5689 | 7.816 | 1.48915 / 70.04 | element 1 |
| 3 | -335.3716 | 0.3 | air |  |
| 4 | 140.638 | 6.025 | 1.61639 / 44.15 | element 2 |
| 5 | 45.2535 | 8.81 | air |  |
| 6 | 57.6476 | 11.963 | 1.43985 / 94.53 | element 3 |
| 7 | 109.013 | d7 | air |  |
| 8 | 140.905 | 6.209 | 1.61639 / 44.15 | element 4 |
| 9 | 59.1517 | 5.421 | air |  |
| 10 | 89.7738 | 7.46 | 1.43985 / 94.53 | element 5 |
| 11 | -74.4487 | 1.335 | air |  |
| 12 | -57.6329 | 7 | 1.61639 / 44.15 | element 6 |
| 13 | -145.4391 | 15.344 | air |  |
| 14 | 312.0611 | 8.089 | 1.43985 / 94.53 | element 7 |
| 15 | -66.7614 | d15 | air |  |
| 16 | 42.2336 | 4.331 | 1.69417 / 30.83 | element 8 |
| 17 | 254.0344 | 0.3 | air |  |
| 18 | 24.164 | 9.326 | 1.72538 / 34.47 | element 9 |
| 19 | 20.0169 | 1.206 | air |  |
| 20 | 36.3821 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 16.7574 | 2.601 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | -26.7471 | 2.03 | 1.61669 / 44.02 | element 11 |
| 24 | 24.0157 | 5.463 | 1.48915 / 70.04 | element 12 |
| 25 | -17.659 | 4.328 | air |  |
| 26 | -13.4729 | 1.058 | 1.61639 / 44.15 | element 13 |
| 27 | 93.0104 | 4.726 | air |  |
| 28 | 913.0291 | 8.54 | 1.43985 / 94.53 | element 14 |
| 29 | -17.8834 | 0.3 | air |  |
| 30 | 81.9603 | 6.985 | 1.43985 / 94.53 | element 15 |
| 31 | -64.2115 | 3.523 | air |  |
| 32 | 60.0466 | 6.11 | 1.43985 / 94.53 | element 16 |
| 33 | -318.5459 | 19.314 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 3 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 3 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 3 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 26 is printed as 161639 and that of surface 35 as 151825; the sister patent
  US6822806B2 prints 1.61639 and 1.51825.
- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
