# Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1

- lens: US6813088B2/embodiment-1
- source: US6813088B2
- example: Embodiment 1, in text.md
- type: lithography, lenses
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.0227
- wavelength_um: 0.40466
- reading: AI

## Description

A lens that copies a mask at its own size on large printed circuit boards, with the h line of
mercury (404.7 nm), by Fuji Photo Optical, from the patent "Projection optical system and projection
exposure device which uses same". Its two halves are nearly mirror images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm, the wavelength of the lens.

## System

- Object at a distance of 249.886 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: image heights up to 125.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4147.416 | 40.075 | 1.52973 |  |
| 2 | -358.736 | 10.935 | air |  |
| 3 | 245.004 | 28.319 | 1.52973 |  |
| 4 | 522.59 | 107.227 | air |  |
| 5 | 96.118 | 33.381 | 1.49895 |  |
| 6 | 268.605 | 1.155 | air |  |
| 7 | 80.601 | 26.021 | 1.50726 |  |
| 8 | 279.428 | 3.375 | air |  |
| 9 | 340.818 | 6.916 | 1.59065 |  |
| 10 | 49.175 | 11.468 | air |  |
| 11 | 60.172 | 14.287 | 1.49895 |  |
| 12 | 55.864 | 21.248 | air |  |
| 13 | infinity | 21.248 | air | stop |
| 14 | -55.864 | 14.287 | 1.49895 |  |
| 15 | -60.172 | 11.468 | air |  |
| 16 | -49.175 | 6.916 | 1.59065 |  |
| 17 | -340.818 | 3.375 | air |  |
| 18 | -279.428 | 26.021 | 1.50726 |  |
| 19 | -80.601 | 1.155 | air |  |
| 20 | -268.605 | 33.381 | 1.49895 |  |
| 21 | -96.118 | 107.227 | air |  |
| 22 | -522.59 | 28.319 | 1.52973 |  |
| 23 | -245.004 | 10.935 | air |  |
| 24 | 358.736 | 40.075 | 1.52973 |  |
| 25 | -4147.416 | 249.887 | air |  |

The number in the material column is the index at 404.7 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | far object | 2000 | mm | 0.002 | printed | text |
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: 2000 mm is printed, and the table gives it.
- Object and image distance: not printed. They are calculated for a copy at the size of the mask.
- Aperture: F/11 is printed for a far object. At a 1:1 copy the light cone is half as wide.
- With NA 0.0227 the path difference on the axis is 0.007 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
