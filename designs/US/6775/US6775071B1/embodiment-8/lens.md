# Film scanning zoom lens at constant object to image distance, 0.3x to 0.5x, embodiment 8

- lens: US6775071B1/embodiment-8
- source: US6775071B1
- example: Embodiment 8, numerical data 8 in text.md
- type: finite-distance zoom lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 120.75 to 503.21
- f_number: 3.5 to 4.037
- magnification: -0.3 to -0.5
- wavelength_um: 0.54607
- reading: AI

## Description

A finite-distance zoom lens by Olympus Corporation from the patent "Image forming optical system and
optical device using the same". It has 21 elements with spherical surfaces only. The focal length is
120.75 to 503.21 mm at f/3.5 to 4.037. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.07 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 28.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.783.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d11 | d21 | d28 | d40 | d44 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 120.75 | 51 | 3.5 | 193.324 | 3 | 3.16 | 20.516 | 11.289 | 0.003270238 |
| 2 | 201.25 | 51 | 3.789 | 142.895 | 43.66 | 6.077 | 27.628 | 11.032 | 0.002278478 |
| 3 | 503.21 | 51 | 4.037 | 90.403 | 80.93 | 8.978 | 34.649 | 16.33 | 0.004126502 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.26 | 1.51825 / 63.93 | element 1 |
| 2 | infinity | 2.74 | air |  |
| 3 | infinity | 35 | air |  |
| 4 | infinity | 60 | 1.51825 / 63.93 | element 2 |
| 5 | infinity | d5 | air |  |
| 6 | -218.393 | 11.966 | 1.48915 / 70.04 | element 3 |
| 7 | -59.981 | 0.724 | air |  |
| 8 | -58.074 | 8 | 1.61639 / 44.15 | element 4 |
| 9 | -192.015 | 0.3 | air |  |
| 10 | 453.258 | 11.399 | 1.43985 / 94.53 | element 5 |
| 11 | -95.008 | d11 | air |  |
| 12 | 111.24 | 6.982 | 1.61639 / 44.15 | element 6 |
| 13 | 49.021 | 0.808 | air |  |
| 14 | 52.125 | 6.307 | 1.43985 / 94.53 | element 7 |
| 15 | -602.409 | 3.345 | air |  |
| 16 | -51.702 | 7 | 1.61639 / 44.15 | element 8 |
| 17 | -123.131 | 0.3 | air |  |
| 18 | -267.367 | 5.244 | 1.43985 / 94.53 | element 9 |
| 19 | -59.23 | 0.3 | air |  |
| 20 | 62.89 | 5.562 | 1.43985 / 94.53 | element 10 |
| 21 | 208.855 | d21 | air |  |
| 22 | 109.67 | 4.56 | 1.67765 / 31.84 | element 11 |
| 23 | -261.555 | 4.236 | air |  |
| 24 | 27.656 | 9.66 | 1.83945 / 42.47 | element 12 |
| 25 | 22.416 | 3.719 | air |  |
| 26 | 591.785 | 2 | 1.83945 / 42.47 | element 13 |
| 27 | 32.027 | 2.504 | air |  |
| 28 | infinity | d28 | air | stop |
| 29 | 235.972 | 3.058 | 1.61639 / 44.15 | element 14 |
| 30 | 39.062 | 3.236 | air |  |
| 31 | -23.495 | 6.117 | 1.43985 / 94.53 | element 15 |
| 32 | -17.821 | 0.3 | air |  |
| 33 | -18.08 | 4.802 | 1.61639 / 44.15 | element 16 |
| 34 | -31.126 | 0.3 | air |  |
| 35 | -67.557 | 4.329 | 1.43985 / 94.53 | element 17 |
| 36 | -32.513 | 0.3 | air |  |
| 37 | 81.623 | 4.159 | 1.43985 / 94.53 | element 18 |
| 38 | -357.038 | 0.484 | air |  |
| 39 | 34.763 | 5 | 1.43985 / 94.53 | element 19 |
| 40 | 244.02 | d40 | air |  |
| 41 | infinity | 33 | 1.61173 / 46.3 | element 20 |
| 42 | infinity | 13.2 | 1.51825 / 63.93 | element 21 |
| 43 | infinity | 0.5 | air |  |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m_1 | magnification at position 1 | from the object | -0.3 |  | 0.0006 | printed | numerical data 8 in text.md |
| m_2 | magnification at position 2 | from the object | -0.4 |  | 0.0008 | printed | numerical data 8 in text.md |
| m_3 | magnification at position 3 | from the object | -0.5 |  | 0.001 | printed | numerical data 8 in text.md |
| image | image distance | from the last surface, position 1 | 0 | mm | 0.02 | printed | numerical data 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 22 is damaged in the text; it was taken from the same table in US6822806B2.
- The table counts a plane at the object side as surface 1; the object lies in front of it. The
  light is nearly parallel to the axis on the object side and in front of the prism.
- The same nine tables are printed in US6822806B2; the two were compared digit by digit.
- The table was read by an AI from the text of the patent and traced before it was taken.
