# Relay lens of a rigid endoscope, 7 lenses, NA 0.1

- lens: US11079588B2/example-7
- source: US11079588B2
- example: Example 7 in text.md
- type: relay lens, endoscope
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1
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

- Object at a distance of 4 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.911 | 17.27 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 13.3 | air |  |
| 3 | 20.798 | 7.26 | 1.43875 / 94.93 | element 2 |
| 4 | -9.808 | 0.8 | 1.63387 / 23.38 | element 3 |
| 5 | -8.934 | 4.9 | 1.80625 / 40.91 | element 4, asphere |
| 6 | -18.011 | 1.73 | air |  |
| 7 | infinity | 1.73 | air | stop |
| 8 | 18.011 | 4.9 | 1.80625 / 40.91 | element 5 |
| 9 | 9.808 | 7.26 | 1.43875 / 94.93 | element 6 |
| 10 | -20.798 | 13.3 | air |  |
| 11 | infinity | 17.27 | 1.58913 / 61.14 | element 7 |
| 12 | -20.911 | 4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -5.29386E-05 | 2.57264E-07 | 4.07438E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.024 | printed | Example 7 in text.md |
| image | paraxial image from the last surface | object 4 in front of surface 1 | 4 | mm | 0.02 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One half has no aspheric surface, so the lens is not symmetric and the magnification is -0.98
  although the patent prints equal heights for object and image.
- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0002, 0.0059 and 0.0216 (rms) at the
  image.
- The patent prints a focal length of -5183.95. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
