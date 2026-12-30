# Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 2

- lens: US6813088B2/embodiment-2
- source: US6813088B2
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
exposure device which uses same". Its two halves are nearly mirror images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm, the wavelength of the lens.

## System

- Object at a distance of 253.382 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: image heights up to 125.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4260.221 | 40.415 | 1.52975 |  |
| 2 | -361.76 | 11.226 | air |  |
| 3 | 248.823 | 28.852 | 1.52975 |  |
| 4 | 525.814 | 108.214 | air |  |
| 5 | 96.813 | 32.944 | 1.49898 |  |
| 6 | 270.445 | 1.123 | air |  |
| 7 | 81.77 | 25.195 | 1.50726 |  |
| 8 | 276.381 | 3.799 | air |  |
| 9 | 336.915 | 7.858 | 1.59064 |  |
| 10 | 49.854 | 12.344 | air |  |
| 11 | 60.815 | 14.697 | 1.49898 |  |
| 12 | 56.364 | 21.201 | air |  |
| 13 | infinity | 21.201 | air | stop |
| 14 | -56.364 | 14.697 | 1.49898 |  |
| 15 | -60.815 | 12.344 | air |  |
| 16 | -49.854 | 7.858 | 1.59064 |  |
| 17 | -336.915 | 3.799 | air |  |
| 18 | -276.381 | 25.195 | 1.50726 |  |
| 19 | -81.77 | 1.123 | air |  |
| 20 | -270.445 | 32.944 | 1.49898 |  |
| 21 | -96.813 | 108.214 | air |  |
| 22 | -525.814 | 28.852 | 1.52975 |  |
| 23 | -248.823 | 11.226 | air |  |
| 24 | 361.76 | 40.415 | 1.52975 |  |
| 25 | -4260.221 | 253.382 | air |  |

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
- With NA 0.0227 the path difference on the axis is 0.0084 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
