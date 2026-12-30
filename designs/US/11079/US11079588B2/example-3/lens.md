# Relay lens of a rigid endoscope, 8 lenses, NA 0.12

- lens: US11079588B2/example-3
- source: US11079588B2
- example: Example 3 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.12
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens for the tube of a rigid endoscope. It images the small picture made by the objective once
more, in the same size and upside down, further along the tube. By OLYMPUS CORPORATION, from the
patent "Relay optical system, and optical system for rigid endoscope and rigid endoscope using the
same". Long rod-like lenses fill most of the tube, so that much light gets through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.12.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.434 | 34.48 | 1.69895 / 30.13 | element 1 |
| 2 | -1100.269 | 3.29 | air |  |
| 3 | 28.333 | 4.67 | 1.497 / 81.54 | element 2 |
| 4 | -7.71 | 6 | 1.6485 / 53.02 | element 3 |
| 5 | -24.085 | 0.8 | 1.63387 / 23.38 | element 4 |
| 6 | -21.22 | 2.52 | air | asphere |
| 7 | infinity | 2.52 | air | stop |
| 8 | 21.22 | 0.8 | 1.63387 / 23.38 | element 5, asphere |
| 9 | 24.085 | 6 | 1.6485 / 53.02 | element 6 |
| 10 | 7.71 | 4.67 | 1.497 / 81.54 | element 7 |
| 11 | -28.333 | 3.29 | air |  |
| 12 | 1100.269 | 34.48 | 1.69895 / 30.13 | element 8 |
| 13 | -24.434 | 5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -6.32197E-06 | -1.03462E-07 | -1.28546E-09 |
| 8 | 0 | 6.32197E-06 | 1.03462E-07 | 1.28546E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 3 in text.md |
| image | paraxial image from the last surface | object 5 in front of surface 1 | 5 | mm | 0.02 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0003, 0.0037 and 0.0145 (rms) at the
  image.
- The patent prints a focal length of 4279.87. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
