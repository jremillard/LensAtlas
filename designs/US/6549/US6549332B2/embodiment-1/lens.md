# Mirror lens in one solid block without color error, 39.085 mm, 0.846x

- lens: US6549332B2/embodiment-1
- source: US6549332B2
- example: embodiment 1
- type: reproduction lens
- elements: 1
- surfaces: sphere, mirror
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 39.085
- magnification: 0.846
- wavelength_um: 0.58756
- reading: AI

## Description

One solid block with a hollow front face, a concave mirror at the back, a small convex mirror in front
and a hollow last face. All four are round and have one axis. The center of the front face lies in the
object and the center of the last face in the image. So the light in the middle crosses both faces
straight, and there is no color error. The small mirror blocks part of the light. By Canon, from the
patent "Reflecting optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 90 from surface 1.
- Stop: surface 1.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image: surface 6, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 10 | air | stop |
| 2 | sphere | -100 | 35 | 1.51633 / 64.15 |  |
| 3 | sphere | -100 | -37 | mirror | concave mirror inside the block |
| 4 | sphere | -278.36 | 31 | mirror | convex mirror inside the block |
| 5 | sphere | 30 | 30 | air |  |
| 6 | sphere | infinity |  |  | image |

A mirror sends the light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| efl | focal length |  | 39.085 | mm | 0.05 | printed | head of the table |
| magnification | magnification, absolute value |  | 0.846 |  | 0.001 | printed | head of the table |
| image | paraxial image behind the last surface of the table |  | 30 | mm | 0.01 | printed | last thickness of the table |

## Printed but not compared

- Nothing else.

## Notes

- The patent prints an object distance of -100 mm and a stop 10 mm in front of the block. The text says
  that the center of the front face lies in the object. So the 100 mm count from the front face, and
  the object is 90 mm from the stop. With this the printed image distance and magnification follow.
- The image is upside down, so its magnification is -0.846.
- The patent does not say how large the two mirrors are. In the drawing (FIG. 1) the small mirror blocks
  the light around the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
