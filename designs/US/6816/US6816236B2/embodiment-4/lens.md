# Lithography lens for 1:1 copies, 405 nm, f 1000, embodiment 4

- lens: US6816236B2/embodiment-4
- source: US6816236B2
- example: Embodiment 4, in text.md
- type: lithography, lenses
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.0208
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

- Object at a distance of 138.175 from surface 1.
- Stop: surface 13.
- Numerical aperture at the object 0.0208.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 251.184 | 15.704 | 1.52975 |  |
| 2 | -179.532 | 5.714 | air |  |
| 3 | 152.491 | 10.547 | 1.52975 |  |
| 4 | 484.572 | 32.961 | air |  |
| 5 | -898.824 | 14.867 | 1.49898 |  |
| 6 | 327.806 | 8.576 | air |  |
| 7 | 36.384 | 10.335 | 1.49898 |  |
| 8 | 112.966 | 0.529 | air |  |
| 9 | 31.643 | 9.156 | 1.50726 |  |
| 10 | 104.847 | 2.211 | air |  |
| 11 | 168.708 | 3.541 | 1.63776 |  |
| 12 | 20.07 | 19.414 | air |  |
| 13 | infinity | 19.414 | air | stop |
| 14 | -20.07 | 3.541 | 1.63776 |  |
| 15 | -168.708 | 2.211 | air |  |
| 16 | -104.847 | 9.156 | 1.50726 |  |
| 17 | -31.643 | 0.529 | air |  |
| 18 | -112.966 | 10.335 | 1.49898 |  |
| 19 | -36.384 | 8.576 | air |  |
| 20 | -327.806 | 14.867 | 1.49898 |  |
| 21 | 898.824 | 32.961 | air |  |
| 22 | -484.572 | 10.547 | 1.52975 |  |
| 23 | -152.491 | 5.714 | air |  |
| 24 | 179.532 | 15.704 | 1.52975 |  |
| 25 | -251.184 | 138.175 | air |  |

The number in the material column is the index at 404.7 nm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | far object | 1000 | mm | 0.002 | printed | text |
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal length: 1000 mm is printed, and the table gives it.
- Object and image distance: not printed. They are calculated for a copy at the size of the mask.
- Aperture: F/12 is printed for a far object. At a 1:1 copy the light cone is half as wide.
- With NA 0.0208 the path difference on the axis is 0.00065 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
