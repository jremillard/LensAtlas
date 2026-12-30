# Zoom lens for a copying machine, 208 to 220 mm, 1.5x to 0.64x

- lens: US4624555A/example
- source: US4624555A
- example: Lens data
- type: relay
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A lens by Canon for copying machines that copy larger, smaller or at the same size. It is the same
from both ends: the second half mirrors the first. Four air spaces change together with the place of
the lens, while paper and drum stay 891.5 mm apart. The lens and its stop are cut flat at the top
and bottom, because it only has to image a narrow slit.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Aperture: 37.7 mm diameter at the stop.
- Field: not given in the text.
- Image plane: at the image distance of each position.

| position | focal length | magnification | object distance | d2 | d8 | d9 | d15 | image distance |
|---|---|---|---|---|---|---|---|---|
| 1 | 210.3 | -1.5 | 319.3 | 4.8 | 4.3 | 4.3 | 4.8 | 494.12 |
| 2 | 220 | -1 | 407 | 0.7 | 8.4 | 8.4 | 0.7 | 406.42 |
| 3 | 208 | -0.64 | 503 | 5.8 | 3.3 | 3.3 | 5.8 | 310.42 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -123.28 | 3.31 | 1.516/64.1 |  |
| 2 | -361.83 | d2 | air |  |
| 3 | 64.43 | 12.73 | 1.717/47.9 |  |
| 4 | -180.59 | 2.65 | air |  |
| 5 | -157.42 | 2.97 | 1.626/35.7 |  |
| 6 | 50.62 | 3.43 | air |  |
| 7 | 118.27 | 4.86 | 1.723/38.0 |  |
| 8 | 1383.3 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -1383.3 | 4.86 | 1.723/38.0 |  |
| 11 | -118.27 | 3.43 | air |  |
| 12 | -50.62 | 2.97 | 1.626/35.7 |  |
| 13 | 157.42 | 2.65 | air |  |
| 14 | 180.59 | 12.73 | 1.717/47.9 |  |
| 15 | -64.43 | d15 | air |  |
| 16 | 361.83 | 3.31 | 1.516/64.1 |  |
| 17 | 123.28 | image distance | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 |  | 210.3 | mm | 0.841 | printed | table |
| f_2 | focal length, position 2 |  | 220.0 | mm | 0.88 | printed | table |
| f_3 | focal length, position 3 |  | 208.0 | mm | 0.832 | printed | table |
| magnification_1 | magnification, position 1 |  | -1.5 |  | 0.01 | printed | table |
| magnification_2 | magnification, position 2 |  | -1 |  | 0.01 | printed | table |
| magnification_3 | magnification, position 3 |  | -0.64 |  | 0.01 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the lens surfaces 1 to 17 without the stop. The stop between surface 8 and
  surface 10 of the patent is row 9 here, so the numbers agree.
- The object distances follow from the text: 407 at equal size, 96 more for the reduction and 87.7
  less for the enlargement. The image distance is what is left of the 891.52 between object and
  image.
- Aperture: the stop is 37.7 mm wide along the slit and only 19 mm across it. The longer side is
  taken here.
- The table was read by an AI from the text of the patent and traced before it was taken.
