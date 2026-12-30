# Infrared lens without germanium for a head-worn thermal camera, 22.9 mm, f/1

- lens: US6456261B1/table-2
- source: US6456261B1
- example: Table 2, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 1.0
- wavelength_um: 10.0
- reading: AI

## Description

A bright lens for a thermal camera that is worn on the head or a helmet. It has no germanium, which
gets opaque when it is hot: two lenses are of AMTIR-1 glass and one very thick one of zinc selenide.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent prints only the index of the window (3.42). Those of the lenses are from the
  refractiveindex.info database for 10 um: AMTIR-1 2.4981, zinc selenide 2.4065.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 9.93.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.371 | 4.369 | 2.4981 | AMTIR-1 |
| 2 | 61.528 | 8.506 | air |  |
| 3 | -30.72 | 15.926 | 2.4065 | zinc selenide |
| 4 | -41.562 | 3.998 | air |  |
| 5 | infinity | 0.997 | air | stop |
| 6 | 29.401 | 15.584 | 2.4981 | AMTIR-1 |
| 7 | 61.731 | 6.995 | air |  |
| 8 | infinity | 0.635 | 3.42 | window |
| 9 | infinity | 1.04 | air | window |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.86 | mm | 0.15 | printed | table 1, 0.90 inch |
| bf | image distance | behind the window | 1.04 | mm | 0.08 | printed | last distance of table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length, F-number and image size are from table 1, the requirements. The image height is half
  of the diagonal of 11.89 x 15.90 mm.
- On the axis the light of the full opening meets within 0.08 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
