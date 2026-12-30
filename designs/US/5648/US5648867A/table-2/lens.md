# Lens for photo printers that turns the picture, 57 mm, F/8

- lens: US5648867A/table-2
- source: US5648867A
- example: Table 2, in text.md
- type: enlarger lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 56.9
- magnification: -0.109
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Agfa for machines that print photos from film. Two prisms between its halves turn the
picture by 90 degrees, so that prints of different shape fit on the same roll of paper. A third
prism behind the lens shifts the light sideways.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 484.3 from surface 1.
- Stop: surface 10.
- Numerical aperture at the object 0.0056.
- Half field: 20 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.08 | 7 | 1.6940 / 54.5 |  |
| 2 | -116.55 | 3.1 | 1.5421 / 59.4 |  |
| 3 | 29.314 | 6.7 | air |  |
| 4 | infinity | 2.7 | 1.5749 / 57.2 |  |
| 5 | 59.47 | 13.3 | air |  |
| 6 | 1112 | 2.2 | 1.5749 / 57.2 |  |
| 7 | 40 | 5.5 | 1.6167 / 44.1 |  |
| 8 | -112.14 | 11 | air |  |
| 9 | infinity | 44 | 1.7343 / 28.1 | prism that turns the picture |
| 10 | infinity | 0 | air | stop |
| 11 | infinity | 44 | 1.7343 / 28.1 | prism that turns the picture |
| 12 | infinity | 11 | air |  |
| 13 | 84.58 | 5.5 | 1.4879 / 84.1 |  |
| 14 | -59.47 | 2.7 | 1.6167 / 44.1 |  |
| 15 | 88.76 | 2.5 | air |  |
| 16 | -264 | 4.5 | 1.5749 / 57.2 |  |
| 17 | -59.47 | 0.5 | air |  |
| 18 | 112.89 | 5.5 | 1.4879 / 84.1 |  |
| 19 | -112.89 | 4 | air |  |
| 20 | infinity | 78.65 | 1.6241 / 36.1 | rhomboid prism |
| 21 | infinity | 64.7 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.9 | mm | 0.23 | printed | table 1 |
| image | image distance from the last surface | s' | 64.7 | mm | 0.26 | printed | table 2 |
| magnification | magnification from paper to film |  | -0.1089324619 |  | 0.0015 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the paper to the film, the wrong way round for the light. The object here is
  the paper.
- Magnification: printed is -9.18 from film to paper, the table gives -9.09.
- Aperture: printed is only "vignetting-free operating aperture k = 8". From the focal length and
  the magnification this gives a numerical aperture of 0.0056 at the paper.
- Radius 10 is printed twice, once for each prism; the gap between them is 0.
- The prisms are written as plane glass blocks with their light path as thickness.
- The table was read by an AI from the text of the patent and traced before it was taken.
