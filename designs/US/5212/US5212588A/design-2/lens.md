# Two-mirror lithography system for 13 nm, 3.3 times smaller, NA 0.11

- lens: US5212588A/design-2
- source: US5212588A
- example: Design 2, in text.md
- type: lithography, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.303
- numerical_aperture: 0.11
- object_field_mm: 133.352
- wavelength_um: 0.013
- reading: AI

## Description

A mirror system for printing computer chips with extreme ultraviolet light of 13 nm, by the United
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

- Object at a distance of 2112.461005 from surface 1.
- Stop: surface 3, diameter 200.
- Numerical aperture at the object 0.033.
- Field: object heights up to 66.6761.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1777.59247 | -913.336954 | mirror | first mirror, first reflection |
| 2 | even asphere | 1779.26508 | 913.336954 | mirror | second mirror, first reflection |
| 3 | even asphere | 1777.59247 | -913.336954 | mirror | first mirror, second reflection, stop |
| 4 | even asphere | 1779.26508 | 1116.382811 | mirror | second mirror, second reflection |
| 5 | sphere | infinity |  |  | image |

Mirrors in vacuum.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -1.0785118254 | -4.4869423E-11 | -5.9169516E-17 |
| 2 | -0.1132930552 | -4.5937664E-12 | -4.8625754E-18 |
| 3 | -1.0785118254 | -4.4869423E-11 | -5.9169516E-17 |
| 4 | -0.1132930552 | -4.5937664E-12 | -4.8625754E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.303 |  | 0.013 | printed | Table A, reduction factor |
| bf | image from the last mirror |  | 1116.382811 | mm | 0.01 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.11 |  | 0.002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two mirrors, and each reflects the light twice. Surfaces 1 and 3 are the same mirror, and so are 2
  and 4.
- The light on the axis meets within 0.031 waves of 13 nm, so every digit of the table is right.
- Design 5 has the same mirrors with NA 0.125, 60 nm and a picture of 45 x 15 mm, so it is not
  listed on its own. There the last terms are printed with the digits -0.48628754E-17. In this
  design the text has a letter in the middle of that number, and the digit 5 was read from it. The
  difference is too small to matter.
- Magnification: the patent prints a reduction of 3.3 times. The table gives 3.334 times.
- Field: the patent traces points of the mask up to 66.676 mm from the axis. The picture on the
  wafer is 40 x 0.25 mm.
- The mirrors have a hole or a dark middle. The patent prints these radii: first mirror 100 mm
  outside and 41.115 mm inside, second mirror 200 mm outside and 80 mm inside.
- The patent prints a wavefront error (rms) of 0.018 waves in the middle of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
