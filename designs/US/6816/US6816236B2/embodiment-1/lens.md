# Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 1

- lens: US6816236B2/embodiment-1
- source: US6816236B2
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
and light exposure apparatus using it". Its two halves are nearly mirror images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm, the wavelength of the lens.

## System

- Object at a distance of 257.821 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2003.796 | 41.193 | 1.52975 |  |
| 2 | -386.136 | 1.377 | air |  |
| 3 | 331.627 | 32.365 | 1.52975 |  |
| 4 | -5239.961 | 61.49 | air |  |
| 5 | 1027.462 | 23.09 | 1.49898 |  |
| 6 | -2245.495 | 6.199 | air |  |
| 7 | 101.047 | 31.801 | 1.49898 |  |
| 8 | 236.865 | 5.544 | air |  |
| 9 | 95.702 | 35.276 | 1.50726 |  |
| 10 | 174.526 | 5.325 | air |  |
| 11 | 222.906 | 8.305 | 1.65072 |  |
| 12 | 52.634 | 38.097 | air |  |
| 13 | infinity | 38.097 | air | stop |
| 14 | -52.634 | 8.305 | 1.65072 |  |
| 15 | -222.906 | 5.325 | air |  |
| 16 | -174.526 | 35.276 | 1.50726 |  |
| 17 | -95.702 | 5.544 | air |  |
| 18 | -236.865 | 31.801 | 1.49898 |  |
| 19 | -101.047 | 6.199 | air |  |
| 20 | 2245.495 | 23.09 | 1.49898 |  |
| 21 | -1027.462 | 61.49 | air |  |
| 22 | 5239.961 | 32.365 | 1.52975 |  |
| 23 | -331.627 | 1.377 | air |  |
| 24 | 386.136 | 41.193 | 1.52975 |  |
| 25 | 2003.796 | 257.821 | air |  |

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
- With NA 0.0227 the path difference on the axis is 0.0061 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
