# Camera lens for very faint light (living animals, bioluminescence), demagnification 5x

- lens: US6754008B1/demagnification-5
- source: US6754008B1
- example: 5 x in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 75.503
- magnification: -1/5
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens by Xenogen Corporation for a cooled camera that takes pictures of faint light in a
dark box. The base lens makes the picture 5 times smaller; lenses put in front change this to 1.25,
2.5, 7.5 or 10 times. This is the 5x setting. All surfaces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Aperture: 51 mm diameter at the stop.
- Field: image heights up to 13.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d26 |
|---|---|---|---|
| 1 | 75.503 | 231.79 | 10.37166 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 73.7 | air |  |
| 3 | 193.97 | 18 | 1.651 / 56.2 | element 2 |
| 4 | -976.6 | 0.5 | air |  |
| 5 | 87.09 | 16 | 1.6511 / 55.9 | element 3 |
| 6 | 389.2 | 0.5 | air |  |
| 7 | 51.4 | 11.22 | 1.4875 / 70.4 | element 4 |
| 8 | 37 | 23.44 | air |  |
| 9 | -55.3 | 3.5 | 1.7847 / 26.1 | element 5 |
| 10 | 56.14 | 0.01 | 1.52 | element 6 |
| 11 | 56.14 | 21 | 1.744 / 44.8 | element 7 |
| 12 | -89.43 | 2 | air |  |
| 13 | infinity | 4 | 1.5168 / 64.2 | element 8 |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 4 | air |  |
| 16 | infinity | 11.317 | air |  |
| 17 | infinity | 4.52 | air | stop |
| 18 | infinity | 1.5 | air |  |
| 19 | 166.19 | 14 | 1.744 / 44.8 | element 9 |
| 20 | -112.47 | 0.5 | air |  |
| 21 | 45.19 | 32 | 1.744 / 44.8 | element 10 |
| 22 | -62.74 | 0.01 | 1.52 | element 11 |
| 23 | -62.74 | 3.37 | 1.7847 / 26.1 | element 12 |
| 24 | 50.59 | 5.54 | air |  |
| 25 | infinity | 3.175 | 1.4585 / 67.8 | element 13 |
| 26 | infinity | d26 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| demagnification | size of the object divided by the size of the image, absolute value | nominal value | 5 |  | 0.25 | printed | the description in text.md |
| image | image distance | from the last surface of the CCD window | 10 | mm | 0.5 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed demagnification is a nominal value: the table gives 4.85. The paraxial image lies
  10.37 mm behind the window, the table says 10.00: the lens is so fast that the best focus lies in
  front of the paraxial one.
- The cement layers (index about 1.52, 0.01 mm) are entered as printed. The window of the box, the
  filter wheel (one filter in, the second place empty) and the window of the CCD are part of the
  table.
- Aperture: the table prints an iris of 51 mm. That gives f/0.923 at the image; the patent says
  about f/0.9 to f/1.1.
- Field: the patent gives most of its values for a picture of 26 mm diameter; the sensor is 26 x 26
  mm. The light falls to about 72 % at 36 mm (45 % at a demagnification of 1.25).
- The table was read by an AI from the text of the patent and traced before it was taken.
