# Lithography lens for 1:1 copies, 405 nm, f 2000, embodiment 3

- lens: US6813088B2/embodiment-3
- source: US6813088B2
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
exposure device which uses same". Its two halves are nearly mirror images of each other.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index at 404.7 nm, the wavelength of the lens.

## System

- Object at a distance of 243.305 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0227.
- Field: image heights up to 125.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4158.94 | 39.139 | 1.52975 |  |
| 2 | -349.647 | 10.987 | air |  |
| 3 | 238.434 | 27.97 | 1.52975 |  |
| 4 | 509.663 | 104.553 | air |  |
| 5 | 93.638 | 32.459 | 1.49898 |  |
| 6 | 261.559 | 1.096 | air |  |
| 7 | 78.497 | 25.158 | 1.50726 |  |
| 8 | 272.203 | 3.364 | air |  |
| 9 | 332.21 | 6.881 | 1.59064 |  |
| 10 | 47.904 | 11.24 | air |  |
| 11 | 58.581 | 14.036 | 1.49898 |  |
| 12 | 54.334 | 20.625 | air |  |
| 13 | infinity | 20.625 | air | stop |
| 14 | -54.334 | 14.036 | 1.49898 |  |
| 15 | -58.581 | 11.24 | air |  |
| 16 | -47.904 | 6.881 | 1.59064 |  |
| 17 | -332.21 | 3.364 | air |  |
| 18 | -272.203 | 25.158 | 1.50726 |  |
| 19 | -78.497 | 1.096 | air |  |
| 20 | -261.559 | 32.459 | 1.49898 |  |
| 21 | -93.638 | 104.553 | air |  |
| 22 | -509.663 | 27.97 | 1.52975 |  |
| 23 | -238.434 | 10.987 | air |  |
| 24 | 349.647 | 39.139 | 1.52975 |  |
| 25 | -4158.94 | 243.305 | air |  |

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
- With NA 0.0227 the path difference on the axis is 0.0069 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
