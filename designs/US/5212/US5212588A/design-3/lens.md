# Two-mirror lithography system for 60 nm, 3.3 times smaller, NA 0.2

- lens: US5212588A/design-3
- source: US5212588A
- example: Design 3, in text.md
- type: lithography, mirrors
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: mirrors only
- configurations: 1
- object: finite
- magnification: 0.303
- numerical_aperture: 0.2
- object_field_mm: 145.131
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

- Object at a distance of 2179.315832 from surface 1.
- Stop: surface 3, diameter 360.
- Numerical aperture at the object 0.05847.
- Field: object heights up to 72.5654.
- Image: surface 5, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 1762.59624 | -917.387909 | mirror | first mirror, first reflection |
| 2 | even asphere | 1779.7841 | 917.387909 | mirror | second mirror, first reflection |
| 3 | even asphere | 1762.59624 | -917.387909 | mirror | first mirror, second reflection, stop |
| 4 | even asphere | 1779.7841 | 1116.395648 | mirror | second mirror, second reflection |
| 5 | sphere | infinity |  |  | image |

Mirrors in vacuum.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -1.059176035 | -4.4866691E-11 | -5.9681694E-17 | 7.6701423E-24 |
| 2 | -0.1111288125 | -4.4963481E-12 | -4.5136551E-18 | -2.8646191E-24 |
| 3 | -1.059176035 | -4.4866691E-11 | -5.9681694E-17 | 7.6701423E-24 |
| 4 | -0.1111288125 | -4.4963481E-12 | -4.5136551E-18 | -2.8646191E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | paraxial | 0.303 |  | 0.013 | printed | Table A, reduction factor |
| bf | image from the last mirror |  | 1116.395648 | mm | 0.01 | printed | the last distance of the table |
| na_image | numerical aperture at the image | axis | 0.2 |  | 0.002 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two mirrors, and each reflects the light twice. Surfaces 1 and 3 are the same mirror, and so are 2
  and 4.
- The light on the axis meets within 0.083 waves of 60 nm.
- The last term of the second mirror (r^8) is printed as 0.28646191E-23. With a minus sign the light
  on the axis meets within 0.08 waves, as printed there are 8 waves, and the patent promises 0.020
  waves (rms). So the sign is corrected here.
- Magnification: the patent prints a reduction of 3.3 times. The table gives 3.421 times.
- Field: the patent traces points of the mask up to 72.565 mm from the axis. The picture on the
  wafer is 30 x 30 mm.
- The mirrors have a hole or a dark middle. The patent prints these radii: first mirror 180 mm
  outside and 65 mm inside, second mirror 334 mm outside and 76 mm inside.
- The patent prints a wavefront error (rms) of 0.02 waves in the middle of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
