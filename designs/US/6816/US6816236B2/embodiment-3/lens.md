# Lithography lens for 1:1 copies, 405 nm, f 1500, embodiment 3

- lens: US6816236B2/embodiment-3
- source: US6816236B2
- example: Embodiment 3, in text.md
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
and light exposure apparatus using it". Its two halves are nearly mirror images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm, the wavelength of the lens.

## System

- Object at a distance of 192.384 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 354.641 | 22.81 | 1.52975 |  |
| 2 | -253.815 | 9.199 | air |  |
| 3 | 215.696 | 14.682 | 1.52975 |  |
| 4 | 693.662 | 46.926 | air |  |
| 5 | -1496.025 | 21.334 | 1.49898 |  |
| 6 | 480.589 | 12.982 | air |  |
| 7 | 51.578 | 14.332 | 1.49898 |  |
| 8 | 160.571 | 2.99 | air |  |
| 9 | 44.86 | 15.34 | 1.50726 |  |
| 10 | 149.013 | 1.066 | air |  |
| 11 | 238.468 | 3.965 | 1.63776 |  |
| 12 | 28.481 | 26.197 | air |  |
| 13 | infinity | 26.197 | air | stop |
| 14 | -28.481 | 3.965 | 1.63776 |  |
| 15 | -238.468 | 1.066 | air |  |
| 16 | -149.013 | 15.34 | 1.50726 |  |
| 17 | -44.86 | 2.99 | air |  |
| 18 | -160.571 | 14.332 | 1.49898 |  |
| 19 | -51.578 | 12.982 | air |  |
| 20 | -480.589 | 21.334 | 1.49898 |  |
| 21 | 1496.025 | 46.926 | air |  |
| 22 | -693.662 | 14.682 | 1.52975 |  |
| 23 | -215.696 | 9.199 | air |  |
| 24 | 253.815 | 22.81 | 1.52975 |  |
| 25 | -354.641 | 192.384 | air |  |

The number in the material column is the index at 404.7 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | far object | 1500 | mm | 0.002 | printed | text |
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: 1500 mm is printed, and the table gives it.
- Object and image distance: not printed. They are calculated for a copy at the size of the mask.
- Aperture: F/11 is printed for a far object. At a 1:1 copy the light cone is half as wide.
- With NA 0.0227 the path difference on the axis is 0.0022 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
