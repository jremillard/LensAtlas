# Projection optics for extreme ultraviolet lithography, 2 mirrors, 5x, NA 0.4, curved reticle, Forbes Qbfs

- lens: US11934105B2/example-2
- source: US11934105B2
- type: lithography, mirrors
- elements: 2
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.4
- magnification: 5
- object_field_mm: 5
- wavelength_um: 0.0135
- example: example 2, table 3 and 4
- surfaces: Forbes Qbfs
- reading: AI

## Description

Two mirrors with a hole that image a pattern of lines from a curved reticle onto a wafer, five times
smaller, with extreme ultraviolet light. By Nikon, from the patent "EUV lithography system for dense
line patterning". It is the smaller one of the two designs. The shape of the mirrors is given with
Forbes Qbfs polynomials.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the reticle, against the light, as in the patent. Thickness is
  the distance to the next surface along z, negative after a mirror, until the next mirror.
- Forbes Qbfs asphere: z = c r² / (1 + sqrt(1 - c² r²)) + u² (1 - u²) / sqrt(1 - c² r²) × (sum of
  Qbfs_m times B_m(u²)), with u = r/r_norm. The sphere with the printed radius is the best-fit
  sphere. B_0 = 1, B_1 = (13 - 16x) / sqrt(19), B_2 = sqrt(2/95) (29 - 4x (25 - 19x)), B_3 =
  sqrt(2/2545) (207 - 4x (315 - x (577 - 320x))), with x = u². The patent calls the terms Q4, Q6, Q8
  and Q10. Here they are Qbfs0 to Qbfs3.

## System

- Object at a distance of 335.85771 from surface 1.
- Numerical aperture at the object 0.4.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Fields, object height in mm as (x, y): (0, 0), (0, 2.5).
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: surface 3, sphere with the radius -473.6304092.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | Forbes Qbfs | -376.6289814 | -309.85771 | mirror | secondary mirror |
| 2 | Forbes Qbfs | -315.7135654 | 474 | mirror | primary mirror |
| 3 | sphere | -473.6304092 |  |  | image, the reticle |

| surface | r_norm | Qbfs0 | Qbfs1 | Qbfs2 | Qbfs3 |
|---|---|---|---|---|---|
| 1 | 1.37E+02 | 8.36E-02 | -2.22E-03 | 7.81E-05 | -2.72E-06 |
| 2 | 4.47E+01 | 1.26E-01 | -2.36E-03 | 8.38E-05 | -3.02E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -5 |  | 0.02 | printed | text, reduction 5x |
| bf | paraxial focus from surface 2 |  | 474 | mm | 1.9 | printed | table 3, thickness |

## Printed but not compared

- The error of the wavefront and the plots: see the PDF.
- Semiapertures: 137.7012608 of the secondary mirror, 39.6939682 of the primary one.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. All rays up to NA 0.4 meet within 0.004 mm of the axis at the printed distance, and the
  magnification is -5.000. With the other sign of the terms they miss by 2.8 mm. The rest is due to
  the coefficients, which are printed with three digits.
- The patent also prints the entrance pupil: 543.6 mm from the reticle and about 88 mm wide.
