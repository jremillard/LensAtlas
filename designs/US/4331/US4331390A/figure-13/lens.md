# Copying system for microcircuits, 1:1, F/2, with one common center, figure 13

- lens: US4331390A/figure-13
- source: US4331390A
- example: Figure 13, in text.md
- type: lithography, mirrors and lenses
- elements: 3
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1.0
- numerical_aperture: 0.25
- wavelength_um: 0.6328
- reading: AI

## Description

A system that copies a pattern at its own size onto a microcircuit chip, by Perkin-Elmer. It has a
bent lens that the light passes four times, a large mirror that it meets twice, and a small mirror.
All surfaces have the same center, and object and image lie in the plane of that center, on both
sides of it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as the patent prints it.
- The patent gives no unit of length. Mm are used here.

## System

- Object at a distance of 2.5 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.25.
- Field: object heights up to 2.1.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -2.5 | 0.9665 | 1.5 | shell |
| 2 | sphere | -3.4665 | 2.2446 | air |  |
| 3 | sphere | -5.7111 | -2.2446 | mirror | primary mirror |
| 4 | sphere | -3.4665 | -0.9665 | 1.5 | shell, way back |
| 5 | sphere | -2.5 | -0.1303 | air |  |
| 6 | sphere | -2.3697 | 0.1303 | mirror | secondary mirror |
| 7 | sphere | -2.5 | 0.9665 | 1.5 | shell, third pass |
| 8 | sphere | -3.4665 | 2.2446 | air |  |
| 9 | sphere | -5.7111 | -2.2446 | mirror | primary mirror, second time |
| 10 | sphere | -3.4665 | -0.9665 | 1.5 | shell, fourth pass |
| 11 | sphere | -2.5 | -2.5 | air |  |
| 12 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 1 |  | 0.004 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent lists each surface once. The way of the light through the shell and back was added
  here.
- Field: the text gives 1.78 to 2.10 as the distance of the good picture from the center.
- Aperture: F/2 is printed, which is a numerical aperture of 0.25.
- Stop: the small mirror, where the mask side parallel rays meet. The text does not name it.
- The table was read by an AI from the text of the patent and traced before it was taken.
