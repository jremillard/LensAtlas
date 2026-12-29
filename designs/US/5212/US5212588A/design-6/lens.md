# Two-mirror lithography system for 193 nm, 3.3 times smaller, NA 0.3

- lens: US5212588A/design-6
- source: US5212588A
- example: Design 6, in text.md
- type: lithography, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.303
- numerical_aperture: 0.3
- object_field_mm: 96.754
- wavelength_um: 0.193
- reading: AI

## Description

A mirror system for printing computer chips with deep ultraviolet light of 193 nm, by the United
States Department of Energy, from the patent "Reflective optical imaging system for extreme
ultraviolet wavelengths". Only two mirrors on one axis, both a little aspheric. The light is
reflected twice by each one and passes through holes in the middle. The picture on the wafer is
smaller than the mask.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- There is no glass. Everything is in vacuum.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2181.511134 from surface 1.
- Stop: surface 3, diameter 540.
- Numerical aperture at the object 0.0877.
- Field: object heights up to 48.377.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1764.53736 | -917.308729 | mirror | first mirror, first reflection |
| 2 | even asphere | 1780.03913 | 917.308729 | mirror | second mirror, first reflection |
| 3 | even asphere | 1764.53736 | -917.308729 | mirror | first mirror, second reflection, stop |
| 4 | even asphere | 1780.03913 | 1115.459595 | mirror | second mirror, second reflection |
| 5 | sphere | infinity |  |  | image |

Mirrors in vacuum.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.0112195272 | -4.3782954E-11 | -5.3282998E-17 | -2.6252808E-23 |
| 2 | -0.1066135045 | -4.3876219E-12 | -4.0585805E-18 | -3.6094611E-24 |
| 3 | -1.0112195272 | -4.3782954E-11 | -5.3282998E-17 | -2.6252808E-23 |
| 4 | -0.1066135045 | -4.3876219E-12 | -4.0585805E-18 | -3.6094611E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.303 |  | 0.013 | printed | Table A, reduction factor |
| bf | image from the last mirror |  | 1115.459595 | mm | 0.01 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.3 |  | 0.002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two mirrors, and each reflects the light twice. Surfaces 1 and 3 are the same mirror, and so are 2
  and 4.
- The light on the axis meets within 0.067 waves of 193 nm, so every digit of the table is right.
- Magnification: the patent prints a reduction of 3.3 times. The table gives 3.421 times.
- Field: the patent traces points of the mask up to 48.377 mm from the axis. The picture on the
  wafer is 20 x 20 mm.
- The mirrors have a hole or a dark middle. The patent prints these radii: first mirror 270 mm
  outside and 180 mm inside, second mirror 476 mm outside and 320 mm inside.
- The table was read by an AI from the text of the patent and traced before it was taken.
