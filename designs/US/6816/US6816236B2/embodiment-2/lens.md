# Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 2

- lens: US6816236B2/embodiment-2
- source: US6816236B2
- example: Embodiment 2, in text.md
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

- Object at a distance of 266.899 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1920.323 | 39.661 | 1.52975 |  |
| 2 | -397.408 | 9.167 | air |  |
| 3 | 340.717 | 31.982 | 1.52975 |  |
| 4 | -6343.752 | 54.201 | air |  |
| 5 | 941.954 | 36.208 | 1.49898 |  |
| 6 | -2082.215 | 2.866 | air |  |
| 7 | 103.072 | 35.941 | 1.49898 |  |
| 8 | 239.242 | 0.496 | air |  |
| 9 | 97.608 | 33.813 | 1.50726 |  |
| 10 | 176.588 | 9.681 | air |  |
| 11 | 228.465 | 5.949 | 1.65072 |  |
| 12 | 53.432 | 40.818 | air |  |
| 13 | infinity | 40.818 | air | stop |
| 14 | -53.432 | 5.949 | 1.65072 |  |
| 15 | -228.465 | 9.681 | air |  |
| 16 | -176.588 | 33.813 | 1.50726 |  |
| 17 | -97.608 | 0.496 | air |  |
| 18 | -239.242 | 35.941 | 1.49898 |  |
| 19 | -103.072 | 2.866 | air |  |
| 20 | 2082.215 | 36.208 | 1.49898 |  |
| 21 | -941.954 | 54.201 | air |  |
| 22 | 6343.752 | 31.982 | 1.52975 |  |
| 23 | -340.717 | 9.167 | air |  |
| 24 | 397.408 | 39.661 | 1.52975 |  |
| 25 | 1920.323 | 266.898 | air |  |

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
- With NA 0.0227 the path difference on the axis is 0.0019 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
