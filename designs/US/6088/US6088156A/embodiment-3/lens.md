# Zoom viewfinder, 0.5 to 1.13 times

- lens: US6088156A/embodiment-3
- source: US6088156A
- example: Third embodiment, in text.md
- type: viewfinder
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom viewfinder for a compact camera, by Olympus. A positive and a negative front lens; the first
gap changes for close objects. A real image is made inside, turned upright by prisms and seen
through an eyepiece. The prisms are given as plane or curved blocks of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: see the table.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

| position | half field (deg) | d2 | d4 | d8 | d10 |
|---|---|---|---|---|---|
| 1 | 24.1 | 1.767 | 12.155 | 1.325 | 1.397 |
| 2 | 15.8 | 1.767 | 6.849 | 4.383 | 3.645 |
| 3 | 10.2 | 1.767 | 2.43 | 3.79 | 8.657 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.415 | 2.57 | 1.7440/44.7 |  |
| 2 | 54.848 | d2 | air |  |
| 3 | -17.458 | 1 | 1.5842/30.5 |  |
| 4 | 10.432 | d4 | air | asphere |
| 5 | 4.972 | 2.82 | 1.4924/57.7 | asphere |
| 6 | -25.625 | 0.2 | air |  |
| 7 | 10.632 | 1.6 | 1.5842/30.5 |  |
| 8 | 4.176 | d8 | air |  |
| 9 | 6.171 | 1.58 | 1.4924/57.7 | asphere |
| 10 | 14.483 | d10 | air |  |
| 11 | infinity | 11.5 | 1.4924/57.7 |  |
| 12 | infinity | 1 | air |  |
| 13 | 14.483 | 30 | 1.4924/57.7 |  |
| 14 | infinity | 0.7 | air |  |
| 15 | 11.845 | 2.25 | 1.4924/57.7 | asphere |
| 16 | -82.814 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -2.2218E-04 | -1.1793E-05 | 6.0251E-07 |
| 5 | 0 | -1.117E-03 | 8.9001E-06 | -2.2201E-06 |
| 9 | 0 | -9.7256E-05 | -3.9153E-05 | 1.4898E-06 |
| 15 | 0 | -1.2848E-04 | 4.336E-07 | -8.5149E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 (wide) | 0.5 |  | 0.006 | printed | Third embodiment, text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 (middle) | 0.75 |  | 0.006 | printed | Third embodiment, text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 (tele) | 1.13 |  | 0.011 | printed | Third embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnifications 0.504, 0.748, 1.121 in the positions 1 to 3;
  the light reaches the eye with -0.50, -0.50, -0.49 diopters (minus: spreading).
- In the patent a front lens is also tilted by 4.3 degrees for far objects, and shifted and tilted
  for near ones, to follow the camera lens beside the finder. Here the finder is centered.
- At the wide position a part of the light for the edge of the field misses surface 5. Radius 13 is
  printed as 14.483, the same number as radius 10; a value near 10.5 would let the light through. It
  can't be proven, so it is kept as printed.
- Spaces for an object at 0.6 m: position 1: d2 4.619; position 2: d2 4.619; position 3: d2 4.619.
- The table was read by an AI from the text of the patent and traced before it was taken.
