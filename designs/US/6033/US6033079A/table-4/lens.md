# Lithography, mirrors, 6 elements

- lens: US6033079A/table-4
- source: US6033079A
- example: table 4 of the patent
- type: lithography, mirrors
- elements: 6
- surfaces: even asphere, mirror
- materials: mirror
- configurations: 1
- object: finite
- numerical_aperture: 0.0625 at the object
- object_field_mm: 124
- wavelength_um: 0.0134
- reading: AI

## Description

A ring-field projection system for extreme ultraviolet lithography with six aspheric mirrors, from
the patent "High numerical aperture ring field projection system for extreme ultraviolet
lithography".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- After a mirror the light runs the other way, so thicknesses are negative until the next mirror.
  The material after a mirror is the one before it.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at a distance of 853.088868 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm, in y: 116, 118, 120, 122, 124.
- Wavelengths: 0.0134 um. The main one is 0.0134 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -884.24901 | -275.277118 | mirror | asphere |
| 2 | even asphere | -2079.98831 | 247.349533 | mirror | stop, asphere |
| 3 | even asphere | 885.59434 | -735.806697 | mirror | asphere |
| 4 | even asphere | 1086.55528 | 1291.683808 | mirror | asphere |
| 5 | even asphere | 426.46618 | -419.170197 | mirror | asphere |
| 6 | even asphere | 518.23488 | 484.113983 | mirror | asphere |
| 7 | sphere | infinity |  |  | image |

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | -2.568087 | -2.49449E-15 | 3.26185E-20 | -3.08806E-25 |
| 2 | 61.688671 | -6.8684E-14 | -1.65948E-18 | -1.62449E-23 |
| 3 | -6.390777 | 4.43004E-15 | -9.81256E-20 | 6.43453E-25 |
| 4 | -0.011987 | 8.4745E-19 | 2.26667E-24 | -6.15312E-30 |
| 5 | 1.574688 | 2.16838E-13 | -8.55144E-18 | 1.90246E-22 |
| 6 | 0.057682 | 9.34362E-17 | 4.67721E-22 | 2.90089E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0051 | printed | text |
| wfe_116 | rms wavefront error | 116 mm object height | 0.014 | waves | 0.004 | printed | table 5 |
| wfe_118 | rms wavefront error | 118 mm object height | 0.008 | waves | 0.004 | printed | table 5 |
| wfe_120 | rms wavefront error | 120 mm object height | 0.015 | waves | 0.004 | printed | table 5 |
| wfe_122 | rms wavefront error | 122 mm object height | 0.008 | waves | 0.004 | printed | table 5 |
| wfe_124 | rms wavefront error | 124 mm object height | 0.013 | waves | 0.004 | printed | table 5 |
| wfe_composite | rms wavefront error, composite |  | 0.012 | waves | 0.004 | printed | text |
| dist_116p0 | chief ray distortion | 116.0 mm object height | 0.27 | nm | 0.08 | printed | table 6 |
| dist_116p8 | chief ray distortion | 116.8 mm object height | 0.23 | nm | 0.08 | printed | table 6 |
| dist_117p6 | chief ray distortion | 117.6 mm object height | 0.18 | nm | 0.08 | printed | table 6 |
| dist_118p4 | chief ray distortion | 118.4 mm object height | 0.11 | nm | 0.08 | printed | table 6 |
| dist_119p2 | chief ray distortion | 119.2 mm object height | 0.05 | nm | 0.08 | printed | table 6 |
| dist_120p0 | chief ray distortion | 120.0 mm object height | 0 | nm | 0.08 | printed | table 6 |
| dist_120p8 | chief ray distortion | 120.8 mm object height | -0.03 | nm | 0.08 | printed | table 6 |
| dist_121p6 | chief ray distortion | 121.6 mm object height | -0.04 | nm | 0.08 | printed | table 6 |
| dist_122p4 | chief ray distortion | 122.4 mm object height | -0.01 | nm | 0.08 | printed | table 6 |
| dist_123p2 | chief ray distortion | 123.2 mm object height | 0.08 | nm | 0.08 | printed | table 6 |
| dist_124p0 | chief ray distortion | 124.0 mm object height | 0.23 | nm | 0.08 | printed | table 6 |
| inc_0 | chief ray incidence | 120 mm object height, at the mask | 4.3 | deg | 0.15 | printed | text |
| inc_1 | chief ray incidence | 120 mm object height, surface 1 | 7.9 | deg | 0.15 | printed | text |
| inc_2 | chief ray incidence | 120 mm object height, surface 2 | 11.5 | deg | 0.15 | printed | text |
| inc_3 | chief ray incidence | 120 mm object height, surface 3 | 14.7 | deg | 0.15 | printed | text |
| inc_4 | chief ray incidence | 120 mm object height, surface 4 | 3.2 | deg | 0.15 | printed | text |
| inc_5 | chief ray incidence | 120 mm object height, surface 5 | 9.2 | deg | 0.15 | printed | text |
| inc_6 | chief ray incidence | 120 mm object height, surface 6 | 3.3 | deg | 0.15 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Distortion is the image height of the chief ray compared with magnification times object height,
  relative to the ring at 120 mm.
- The composite wavefront error is the root mean square over the five fields.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and found no mistake.
