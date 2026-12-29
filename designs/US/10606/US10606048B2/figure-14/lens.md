# Microscope for masks of extreme ultraviolet lithography, 3 mirrors, 350x, third design

- lens: US10606048B2/figure-14
- source: US10606048B2
- example: FIGS. 14 to 16, table 3
- type: microscope objective, mirrors
- elements: 3
- surfaces: even asphere, mirror
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.125 in x, 0.0625 in y
- magnification: 350
- object_field_mm: 0.2 x 0.2
- wavelength_um: 0.0135
- reading: AI

## Description

A microscope with three mirrors that magnifies 350 times and shows defects of the masks for extreme
ultraviolet lithography, with light of 13.5 nm. By Carl Zeiss SMT, from the patent "Imaging optical
unit for a metrology system for examining a lithography mask". The mirrors are conics with one more
term, turned around one common axis. The object is on the axis but the light leaves it under 5 deg,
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
- Numerical aperture at the object 0.125 in x and 0.0625 in y.
- Fields, object height in mm as (x, y): (0, 0), (0.1, 0), (0, -0.1), (0, 0.1). The field of the
  patent is 0.2 mm x 0.2 mm.
- The middle of the light cone at the object is tilted: its slope angle in y is 5 deg.
- Stop: surface 1, an ellipse beside the axis, twice as wide in x as in y. Its middle is about 63 mm
  beside the axis. Its size follows from the numerical aperture.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -469.78806 | -384.351949 | mirror | mirror 1, stop |
| 2 | even asphere | 71.01885038 | 959.6391299 | mirror | mirror 2 |
| 3 | even asphere | 87.21218748 | -1126.10514 | mirror | mirror 3 |
| 4 | sphere | infinity |  |  | image |

| surface | K | A4 |
|---|---|---|
| 1 | -1.3528E-01 | 3.7219E-12 |
| 2 | -1.1024E+00 | 2.2366E-07 |
| 3 | -4.3127E+00 | 2.1218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification | x and y | 350 |  | 1 | printed | text |

## Printed but not compared

- The error of the wavefront: about 0.055, 0.04 and 0.035 wavelengths for the three designs.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. The rays of the full cone meet in the picture within 8.2 um (rms) in the middle of the
  field and within 23 um at its edges and corners. The picture is limited by diffraction: with this
  small aperture and 0.0135 um the spot of light is about 20 um wide or more. The magnification is
  350.09 in x and 350.13 in y.
- The patent prints an angle of 5 deg for this design, 3 deg less than for the other two. It prints
  no numerical aperture for it. The 0.125 by 0.0625 used here is the value of the general part of
  the text.
