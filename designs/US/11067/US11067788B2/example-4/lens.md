# Relay lens of a rigid endoscope, 6 lenses, NA 0.14

- lens: US11067788B2/example-4
- source: US11067788B2
- example: Example 4 in text.md
- type: relay lens, endoscope
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.14
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens for the tube of a rigid endoscope. It images the small picture made by the objective once
more, in the same size and upside down, further along the tube. By OLYMPUS CORPORATION, from the
patent "Bright relay optical system, and optical system for rigid endoscope and rigid endoscope
using the same". Long rod-like lenses fill most of the tube, so that much light gets through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.98 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.14.
- Field: object heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.971 | 27.02 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 0.5 | air |  |
| 3 | 22.22 | 6.02 | 1.43875 / 94.93 | element 2, asphere |
| 4 | -9.172 | 7.29 | 1.834 / 37.16 | element 3 |
| 5 | -16.838 | 2.03 | air |  |
| 6 | infinity | 2.03 | air | stop |
| 7 | 16.838 | 7.29 | 1.834 / 37.16 | element 4 |
| 8 | 9.172 | 6.02 | 1.43875 / 94.93 | element 5 |
| 9 | -22.22 | 0.5 | air | asphere |
| 10 | infinity | 27.02 | 1.58913 / 61.14 | element 6 |
| 11 | -16.971 | 5.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -4.49167E-05 | 6.92624E-07 | -2.78252E-08 |
| 9 | 0 | 4.49167E-05 | -6.92624E-07 | 2.78252E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 4 in text.md |
| image | paraxial image from the last surface | object 5.98 in front of surface 1 | 5.98 | mm | 0.02 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.5 and 3 meet within 0.0022, 0.0049 and 0.0261 (rms) at the image.
- The patent prints a focal length of 2743.06. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
