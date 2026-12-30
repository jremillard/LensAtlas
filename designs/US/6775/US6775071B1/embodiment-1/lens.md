# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 1

- lens: US6775071B1/embodiment-1
- source: US6775071B1
- example: Embodiment 1, numerical data 1 in text.md
- type: finite-distance zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: -602.93 to 1344.6
- f_number: 3.5 to 3.598
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 18 elements with spherical surfaces only. The focal length is
-602.93 to 1344.6 mm at f/3.5 to 3.598. The table gives 3 positions.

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
| 1 | 295.95 | 50 | 3.5 | 39.88 | 109.204 | 3 | 3.552 | 21.051 | -0.000233083 |
| 2 | 1344.6 | 50 | 3.536 | 37.812 | 77.238 | 37.903 | 4.754 | 18.98 | -0.0006431208 |
| 3 | -602.93 | 50 | 3.598 | 44.358 | 48.939 | 60.723 | 6.263 | 16.405 | -0.0003185173 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | d1 | air |  |
| 2 | 189.5313 | 7.308 | 1.48915 / 70.04 | element 1 |
| 3 | -117.0877 | 10.588 | air |  |
| 4 | -6124.8097 | 6.91 | 1.61639 / 44.15 | element 2 |
| 5 | 67.5133 | 12.028 | air |  |
| 6 | 88.2299 | 8.685 | 1.43985 / 94.53 | element 3 |
| 7 | -425.3119 | d7 | air |  |
| 8 | 148.1127 | 6 | 1.61639 / 44.15 | element 4 |
| 9 | 64.7754 | 5.355 | air |  |
| 10 | 88.2208 | 8.016 | 1.43985 / 94.53 | element 5 |
| 11 | -81.9368 | 1.062 | air |  |
| 12 | -69.6148 | 7 | 1.61639 / 44.15 | element 6 |
| 13 | -171.6506 | 17.627 | air |  |
| 14 | 210.1703 | 6.814 | 1.43985 / 94.53 | element 7 |
| 15 | -82.3361 | d15 | air |  |
| 16 | 40.6305 | 4.323 | 1.69417 / 30.83 | element 8 |
| 17 | 250.0598 | 0.3 | air |  |
| 18 | 25.0517 | 9.36 | 1.72538 / 34.47 | element 9 |
| 19 | 21.5375 | 1.156 | air |  |
| 20 | 41.2143 | 2 | 1.72538 / 34.47 | element 10 |
| 21 | 15.8016 | 2.56 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | -29.2488 | 2 | 1.61669 / 44.02 | element 11 |
| 24 | 23.4936 | 7.647 | 1.48915 / 70.04 | element 12 |
| 25 | -17.8845 | 3.043 | air |  |
| 26 | -13.7038 | 1.417 | 1.61639 / 44.15 | element 13 |
| 27 | 89.8893 | 4.829 | air |  |
| 28 | 707.1568 | 8.564 | 1.43985 / 94.53 | element 14 |
| 29 | -18.1649 | 0.325 | air |  |
| 30 | 69.4722 | 5.111 | 1.43985 / 94.53 | element 15 |
| 31 | -90.8646 | 0.3 | air |  |
| 32 | 62.9985 | 4.778 | 1.43985 / 94.53 | element 16 |
| 33 | -179.4454 | d33 | air |  |
| 34 | infinity | 33 | 1.61173 / 46.3 | element 17 |
| 35 | infinity | 13.2 | 1.51825 / 63.93 | element 18 |
| 36 | infinity | 0.5 | air |  |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 1 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 1 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 1 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
