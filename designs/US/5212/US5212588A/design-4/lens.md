# Two-mirror lithography system for 60 nm, 3.5 times smaller, NA 0.25

- lens: US5212588A/design-4
- source: US5212588A
- example: Design 4, in text.md
- type: lithography, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.2857
- numerical_aperture: 0.25
- object_field_mm: 124.033
- wavelength_um: 0.06
- reading: AI

## Description

A mirror system for printing computer chips with extreme ultraviolet light of 60 nm, by the United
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

- Object at a distance of 2204.396014 from surface 1.
- Stop: surface 3, diameter 448.
- Numerical aperture at the object 0.0724.
- Field: object heights up to 62.0166.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1757.45553 | -918.92273 | mirror | first mirror, first reflection |
| 2 | even asphere | 1780.00067 | 918.92273 | mirror | second mirror, first reflection |
| 3 | even asphere | 1757.45553 | -918.92273 | mirror | first mirror, second reflection, stop |
| 4 | even asphere | 1780.00067 | 1116.173808 | mirror | second mirror, second reflection |
| 5 | sphere | infinity |  |  | image |

Mirrors in vacuum.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.053567824 | -4.4825057E-11 | -5.6374571E-17 | -1.825881E-23 |
| 2 | -0.1098000687 | -4.47177E-12 | -4.3106911E-18 | -3.2960971E-24 |
| 3 | -1.053567824 | -4.4825057E-11 | -5.6374571E-17 | -1.825881E-23 |
| 4 | -0.1098000687 | -4.47177E-12 | -4.3106911E-18 | -3.2960971E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.2857 |  | 0.006 | printed | Table A, reduction factor |
| bf | image from the last mirror |  | 1116.173808 | mm | 0.01 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.25 |  | 0.002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two mirrors, and each reflects the light twice. Surfaces 1 and 3 are the same mirror, and so are 2
  and 4.
- The light on the axis meets within 0.15 waves of 60 nm.
- Conic constant of the second mirror: printed -1.109800068715. With -0.109800068715 the light on
  the axis meets within 0.15 waves, as printed there are thousands of waves. The other designs have
  about -0.11 too. So the first digit is corrected here.
- Magnification: the patent prints a reduction of 3.5 times. The table gives 3.453 times.
- Field: the patent traces points of the mask up to 62.017 mm from the axis. The picture on the
  wafer is 25.4 x 25.4 mm.
- The mirrors have a hole or a dark middle. The patent prints these radii: first mirror 224 mm
  outside and 130 mm inside, second mirror 406 mm outside and 250 mm inside.
- The table was read by an AI from the text of the patent and traced before it was taken.
