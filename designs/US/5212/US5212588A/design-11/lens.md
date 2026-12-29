# Two-mirror lithography system for 13 nm, 3.3 times smaller, NA 0.125

- lens: US5212588A/design-11
- source: US5212588A
- example: Design 11, in text.md
- type: lithography, mirrors
- elements: 2
- surfaces: sphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.303
- numerical_aperture: 0.125
- object_field_mm: 47.16
- wavelength_um: 0.013
- reading: AI

## Description

A mirror system for printing computer chips with extreme ultraviolet light of 13 nm, by the United
States Department of Energy, from the patent "Reflective optical imaging system for extreme
ultraviolet wavelengths". Only two mirrors on one axis, both spheres. The light is reflected twice
by each one and passes through holes in the middle. The picture on the wafer is smaller than the
mask.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- There is no glass. Everything is in vacuum.

## System

- Object at a distance of 2110.1812 from surface 1.
- Stop: surface 3, diameter 220.981.
- Numerical aperture at the object 0.03748.
- Field: object heights up to 23.5802.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1772.5136 | -915.19756 | mirror | first mirror, first reflection |
| 2 | sphere | 1779.3538 | 915.19756 | mirror | second mirror, first reflection |
| 3 | sphere | 1772.5136 | -915.19756 | mirror | first mirror, second reflection, stop |
| 4 | sphere | 1779.3538 | 1117.55434 | mirror | second mirror, second reflection |
| 5 | sphere | infinity |  |  | image |

Mirrors in vacuum.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.303 |  | 0.013 | printed | Table A, reduction factor |
| bf | image from the last mirror |  | 1117.55434 | mm | 0.01 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.125 |  | 0.002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two mirrors, and each reflects the light twice. Surfaces 1 and 3 are the same mirror, and so are 2
  and 4.
- The light on the axis meets within 0.13 waves of 13 nm, so every digit of the table is right.
- Magnification: the patent prints a reduction of 3.3 times. The table gives 3.335 times.
- Field: the patent traces points of the mask up to 23.58 mm from the axis. The picture on the wafer
  is 10 x 10 mm.
- The mirrors have a hole or a dark middle. The patent prints these radii: first mirror 110.491 mm
  outside and 32.385 mm inside, second mirror 203.2 mm outside and 59.055 mm inside.
- This is the older design with two spheres, which the patent gives for comparison.
- The table was read by an AI from the text of the patent and traced before it was taken.
