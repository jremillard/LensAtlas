# Lithography, mirrors, 6 elements

- lens: US6033079A/table-1
- source: US6033079A
- example: table 1 of the patent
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

- Object at a distance of 787.392402 from surface 1.
- Stop: surface 2.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm, in y: 116, 118, 120, 122, 124.
- Wavelengths: 0.0134 um. The main one is 0.0134 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -3450.93589 | -630.155208 | mirror | asphere |
| 2 | even asphere | 1532.71144 | 630.310821 | mirror | stop, asphere |
| 3 | even asphere | 653.21356 | -702.980548 | mirror | asphere |
| 4 | even asphere | 1129.74922 | 1368.678937 | mirror | asphere |
| 5 | even asphere | 469.71111 | -441.069409 | mirror | asphere |
| 6 | even asphere | 535.82146 | 487.822906 | mirror | asphere |
| 7 | sphere | infinity |  |  | image |

| surface | K | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|
| 1 | -38.299224 | 2.82365E-16 | 7.30144E-21 | 5.44186E-26 | -2.47051E-30 |
| 2 | -15.017493 | -7.9776E-15 | -7.00433E-20 | -7.84265E-25 | 2.23019E-30 |
| 3 | 0.146559 | 5.7614E-16 | -1.22689E-19 | 5.60985E-24 | -1.58267E-28 |
| 4 | 0.013731 | 5.14091E-18 | -3.16462E-23 | 1.28041E-28 | -2.57739E-34 |
| 5 | 5.109912 | -9.74662E-14 | -8.38936E-18 | -2.89808E-22 | -3.55934E-26 |
| 6 | 0.126157 | 1.41195E-16 | 9.54716E-22 | 5.95577E-27 | 7.43605E-33 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.0051 | printed | text |
| wfe_116 | rms wavefront error | 116 mm object height | 0.014 | waves | 0.004 | printed | table 2 |
| wfe_118 | rms wavefront error | 118 mm object height | 0.015 | waves | 0.004 | printed | table 2 |
| wfe_120 | rms wavefront error | 120 mm object height | 0.024 | waves | 0.004 | printed | table 2 |
| wfe_122 | rms wavefront error | 122 mm object height | 0.014 | waves | 0.004 | printed | table 2 |
| wfe_124 | rms wavefront error | 124 mm object height | 0.02 | waves | 0.004 | printed | table 2 |
| wfe_composite | rms wavefront error, composite |  | 0.018 | waves | 0.004 | printed | text |
| dist_116p0 | chief ray distortion | 116.0 mm object height | -0.01 | nm | 0.08 | printed | table 3 |
| dist_116p8 | chief ray distortion | 116.8 mm object height | 0.2 | nm | 0.08 | printed | table 3 |
| dist_117p6 | chief ray distortion | 117.6 mm object height | 0.27 | nm | 0.08 | printed | table 3 |
| dist_118p4 | chief ray distortion | 118.4 mm object height | 0.25 | nm | 0.08 | printed | table 3 |
| dist_119p2 | chief ray distortion | 119.2 mm object height | 0.14 | nm | 0.08 | printed | table 3 |
| dist_120p0 | chief ray distortion | 120.0 mm object height | 0 | nm | 0.08 | printed | table 3 |
| dist_120p8 | chief ray distortion | 120.8 mm object height | -0.15 | nm | 0.08 | printed | table 3 |
| dist_121p6 | chief ray distortion | 121.6 mm object height | -0.26 | nm | 0.08 | printed | table 3 |
| dist_122p4 | chief ray distortion | 122.4 mm object height | -0.31 | nm | 0.08 | printed | table 3 |
| dist_123p2 | chief ray distortion | 123.2 mm object height | -0.24 | nm | 0.08 | printed | table 3 |
| dist_124p0 | chief ray distortion | 124.0 mm object height | -0.01 | nm | 0.08 | printed | table 3 |
| inc_0 | chief ray incidence | 120 mm object height, at the mask | 4 | deg | 0.15 | printed | text |
| inc_1 | chief ray incidence | 120 mm object height, surface 1 | 5 | deg | 0.15 | printed | text |
| inc_2 | chief ray incidence | 120 mm object height, surface 2 | 6 | deg | 0.15 | printed | text |
| inc_3 | chief ray incidence | 120 mm object height, surface 3 | 12 | deg | 0.15 | printed | text |
| inc_4 | chief ray incidence | 120 mm object height, surface 4 | 3.3 | deg | 0.15 | printed | text |
| inc_5 | chief ray incidence | 120 mm object height, surface 5 | 8.8 | deg | 0.15 | printed | text |
| inc_6 | chief ray incidence | 120 mm object height, surface 6 | 3.3 | deg | 0.15 | printed | text |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- Distortion is the image height of the chief ray compared with magnification times object height,
  relative to the ring at 120 mm.
- The composite wavefront error is the root mean square over the five fields.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and found no mistake.
