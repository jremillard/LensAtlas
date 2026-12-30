# Relay lens of a rigid endoscope, 6 lenses, NA 0.08

- lens: US11079588B2/example-5
- source: US11079588B2
- example: Example 5 in text.md
- type: relay lens, endoscope
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.08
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
- Stop: surface 4.
- Numerical aperture at the object 0.08.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.172 | 24.09 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 11.53 | air |  |
| 3 | 8.215 | 11.03 | 1.43875 / 94.93 | element 2 |
| 4 | infinity | 0 | 1.43875 / 94.93 | stop, element 3 |
| 5 | -5.097 | 0.5 | 1.63387 / 23.38 | element 4 |
| 6 | -4.713 | 4.93 | 1.80625 / 40.91 | element 5, asphere |
| 7 | -11.13 | 11.53 | air |  |
| 8 | infinity | 24.09 | 1.58913 / 61.14 | element 6 |
| 9 | -18.172 | 5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -1.85896E-04 | 2.18965E-05 | 1.2557E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.084 | printed | Example 5 in text.md |
| image | paraxial image from the last surface | object 5 in front of surface 1 | 5 | mm | 0.02 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is not symmetric. The calculated magnification is -1.07; the patent prints 1.0 and equal
  heights for object and image.
- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0003, 0.0071 and 0.0259 (rms) at the
  image.
- The patent prints a focal length of -144.82. The lens is nearly afocal, so this number says
  little; it belongs to the e line (calculated there: -144.8).
- The table was read by an AI from the text of the patent and traced before it was taken.
