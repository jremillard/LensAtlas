# Camera lens for very faint light (living animals, bioluminescence), demagnification 1.25x

- lens: US6754008B1/demagnification-1-25
- source: US6754008B1
- example: 1.25 x in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 185.26
- magnification: -1/1.25
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast lens by Xenogen Corporation for a cooled camera that takes pictures of faint light in a
dark box. The base lens makes the picture 5 times smaller; lenses put in front change this to 1.25,
2.5, 7.5 or 10 times. This is the 1.25x setting. All surfaces are spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 23.
- Aperture: 51 mm diameter at the stop.
- Field: image heights up to 13.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d32 |
|---|---|---|---|
| 1 | 185.26 | 28.73 | 10.48456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 6 | 1.5168 / 64.2 | element 1 |
| 2 | infinity | 15.45 | air |  |
| 3 | -227.53 | 23.34 | 1.6511 / 55.9 | element 2 |
| 4 | -62.74 | 0.5 | air |  |
| 5 | -193.97 | 5 | 1.7847 / 26.1 | element 3 |
| 6 | 171.2 | 0.01 | 1.52 | element 4 |
| 7 | 171.2 | 29.4 | 1.6511 / 55.9 | element 5 |
| 8 | -101.28 | 5 | air |  |
| 9 | 193.97 | 18 | 1.651 / 56.2 | element 6 |
| 10 | -976.6 | 0.5 | air |  |
| 11 | 87.09 | 16 | 1.6511 / 55.9 | element 7 |
| 12 | 389.2 | 0.5 | air |  |
| 13 | 51.4 | 11.22 | 1.4875 / 70.4 | element 8 |
| 14 | 37 | 23.44 | air |  |
| 15 | -55.3 | 3.5 | 1.7847 / 26.1 | element 9 |
| 16 | 56.14 | 0.01 | 1.52 | element 10 |
| 17 | 56.14 | 21 | 1.744 / 44.8 | element 11 |
| 18 | -89.43 | 2 | air |  |
| 19 | infinity | 4 | 1.5168 / 64.2 | element 12 |
| 20 | infinity | 2 | air |  |
| 21 | infinity | 4 | air |  |
| 22 | infinity | 11.317 | air |  |
| 23 | infinity | 4.52 | air | stop |
| 24 | infinity | 1.5 | air |  |
| 25 | 166.19 | 14 | 1.744 / 44.8 | element 13 |
| 26 | -112.47 | 0.5 | air |  |
| 27 | 45.19 | 32 | 1.744 / 44.8 | element 14 |
| 28 | -62.74 | 0.01 | 1.52 | element 15 |
| 29 | -62.74 | 3.37 | 1.7847 / 26.1 | element 16 |
| 30 | 50.59 | 5.54 | air |  |
| 31 | infinity | 3.175 | 1.4585 / 67.8 | element 17 |
| 32 | infinity | d32 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| demagnification | size of the object divided by the size of the image, absolute value | nominal value | 1.25 |  | 0.0625 | printed | the description in text.md |
| image | image distance | from the last surface of the CCD window | 10 | mm | 0.5 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed demagnification is a nominal value: the table gives 1.28. The paraxial image lies
  10.48 mm behind the window, the table says 10.00: the lens is so fast that the best focus lies in
  front of the paraxial one.
- The cement layers (index about 1.52, 0.01 mm) are entered as printed. The window of the box, the
  filter wheel (one filter in, the second place empty) and the window of the CCD are part of the
  table.
- The lenses in front come from the table of the attachment, the rest from table 1.
- Aperture: the table prints an iris of 51 mm. That gives f/0.926 at the image; the patent says
  about f/0.9 to f/1.1.
- Field: the patent gives most of its values for a picture of 26 mm diameter; the sensor is 26 x 26
  mm. The light falls to about 72 % at 36 mm (45 % at a demagnification of 1.25).
- The table was read by an AI from the text of the patent and traced before it was taken.
