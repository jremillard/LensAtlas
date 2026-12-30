# Relay lens of a rigid endoscope, 8 lenses, NA 0.09

- lens: US11079588B2/example-4
- source: US11079588B2
- example: Example 4 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.09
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
- Numerical aperture at the object 0.09.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.449 | 33.69 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 2.38 | air |  |
| 3 | 19.258 | 2.23 | 1.51633 / 64.14 | element 2 |
| 4 | -10.902 | 0.5 | 1.63387 / 23.38 | element 3 |
| 5 | -8.243 | 3.03 | 1.9027 / 31 | element 4, asphere |
| 6 | -19.416 | 2.02 | air |  |
| 7 | infinity | 2.02 | air | stop |
| 8 | 19.416 | 3.03 | 1.9027 / 31 | element 5 |
| 9 | 8.243 | 0.5 | 1.63387 / 23.38 | element 6, asphere |
| 10 | 10.902 | 2.23 | 1.51633 / 64.14 | element 7 |
| 11 | -19.258 | 2.38 | air |  |
| 12 | infinity | 33.69 | 1.58913 / 61.14 | element 8 |
| 13 | -17.449 | 5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 2.0532E-05 | 1.31245E-06 | -2.73124E-08 |
| 9 | 0 | -2.0532E-05 | -1.31245E-06 | 2.73124E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 4 in text.md |
| image | paraxial image from the last surface | object 5 in front of surface 1 | 5 | mm | 0.02 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0003, 0.0066 and 0.0255 (rms) at the
  image.
- The patent prints a focal length of 2912.93. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
