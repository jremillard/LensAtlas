# Microscope for masks of extreme ultraviolet lithography, 3 mirrors, 350x, second design

- lens: US10606048B2/figure-12
- source: US10606048B2
- example: FIGS. 12 and 13, table 2
- type: microscope objective, mirrors
- elements: 3
- surfaces: even asphere, mirror
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.12 in x, 0.06 in y
- magnification: 350
- object_field_mm: 0.2 x 0.2
- wavelength_um: 0.0135
- reading: AI

## Description

A microscope with three mirrors that magnifies 350 times and shows defects of the masks for extreme
ultraviolet lithography, with light of 13.5 nm. By Carl Zeiss SMT, from the patent "Imaging optical
unit for a metrology system for examining a lithography mask". The mirrors are conics with one more
term, turned around one common axis. The object is on the axis but the light leaves it under 8 deg,
so it uses only a part of the first mirror beside the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere. The patent calls A4 A.

## System

- Object at a distance of 724.7161632 from surface 1.
- Numerical aperture at the object 0.12 in x and 0.06 in y.
- Fields, object height in mm as (x, y): (0, 0), (0.1, 0), (0, -0.1), (0, 0.1). The field of the
  patent is 0.2 mm x 0.2 mm.
- The middle of the light cone at the object is tilted: its slope angle in y is 8 deg.
- Stop: surface 1, an ellipse beside the axis, twice as wide in x as in y. Its middle is about 100
  mm beside the axis. Its size follows from the numerical aperture.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -470.618831 | -386.944702 | mirror | mirror 1, stop |
| 2 | even asphere | 74.15451386 | 962.2282986 | mirror | mirror 2 |
| 3 | even asphere | 89.29603749 | -1199.98299 | mirror | mirror 3 |
| 4 | sphere | infinity |  |  | image |

| surface | K | A4 |
|---|---|---|
| 1 | -1.3703E-01 | 9.7519E-13 |
| 2 | -1.5014E+00 | 3.1711E-07 |
| 3 | -9.1238E+00 | 1.0284E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 350 |  | 1 | printed | text |

## Printed but not compared

- The error of the wavefront: about 0.055, 0.04 and 0.035 wavelengths for the three designs.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays of the full cone meet in the picture within 7.2 um (rms) in the middle of the
  field and within 13 um at its edges and corners. The picture is limited by diffraction: with this
  small aperture and 0.0135 um the spot of light is about 20 um wide or more. The magnification is
  350.11 in x and 350.20 in y.
- The patent prints no numerical aperture for this design. It says that the stop is the same as in
  the first one, so 0.12 by 0.06 is used.
