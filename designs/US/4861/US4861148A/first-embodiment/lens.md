# Lithography lens with four mirrors and two plates, 1/5, NA 0.38, 200 nm

- lens: US4861148A/first-embodiment
- source: US4861148A
- example: First embodiment
- type: lithography, mirrors and lenses
- elements: 6
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- numerical_aperture: 0.38
- wavelength_um: 0.2
- reading: AI

## Description

A lens by Matsushita that prints chip patterns with light of 200 nm, where only quartz glass is
clear. Two pairs of hollow and bulging mirrors do the imaging. They sit round a common center, so
the picture outside the axis is as good as on it. Two thin aspheric quartz plates between them take
away the spherical aberration. All mirrors have a hole for the light, so the middle of the beam is
missing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 200 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 271.1 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.076.
- Field: not given in the text.
- Image: surface 9, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 322.342 | -120.17 | mirror |  |
| 2 | even asphere | 442.512 | 442.512 | mirror |  |
| 3 | even asphere | infinity | 5.935 | 1.560769 |  |
| 4 | sphere | infinity | 0.119 | air |  |
| 5 | sphere | infinity | 5.935 | 1.560769 |  |
| 6 | even asphere | infinity | 88.502 | air |  |
| 7 | even asphere | -88.502 | -24.034 | mirror |  |
| 8 | sphere | -64.468 | 54.2315 | mirror |  |
| 9 | sphere | infinity |  |  | image |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.67E-11 | -4.08E-16 | -3.42E-21 | 3.73E-27 |
| 3 | 0 | -2.31E-09 | -8.16E-15 | -2.51E-20 | 8.64E-26 |
| 6 | 0 | 2.88E-07 | 2.54E-11 | 1.96E-15 | -1.69E-19 |
| 7 | 0 | 2.08E-09 | 1.27E-12 | 2.68E-16 | -7.28E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | data of the whole system |
| magnification | magnification |  | -0.2 |  | 0.001 | printed | data of the whole system, 1/5 |

## Printed but not compared

- The curves of the aberrations. See [text.md](../text.md).

## Notes

- The table of the aspheres has two mistakes. It gives its last line to r_8, but the first table and
  the text say that r_7, the hollow mirror, is aspheric and r_8 is a sphere. And A4 of r_6 is
  printed with a minus sign, -2.88 x 10^-7. With the line at surface 7 and with +2.88 x 10^-7 the
  light meets in one point to 2.3 waves at the full aperture; no other choice of signs comes below
  100 waves. The rest is about what the three printed digits of the terms allow.
- The object distance is not printed. 271.1 is the distance at which the magnification is 1/5; the
  light is then nearly parallel between the plates. The last thickness follows from it.
- Aperture: 0.076 at the object and 0.38 at the image are printed for the third embodiment, which
  has the same F-number of 1.3.
- The table was read by an AI from the text of the patent and traced before it was taken.
