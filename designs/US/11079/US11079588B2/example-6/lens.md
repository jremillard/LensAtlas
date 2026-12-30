# Relay lens of a rigid endoscope, 8 lenses, NA 0.1

- lens: US11079588B2/example-6
- source: US11079588B2
- example: Example 6 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere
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

## System

- Object at a distance of 5 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.297 | 33.84 | 1.69895 / 30.13 | element 1 |
| 2 | -54.889 | 0.65 | air |  |
| 3 | 21.275 | 3.82 | 1.497 / 81.54 | element 2 |
| 4 | -11.733 | 0.8 | 1.63387 / 23.38 | element 3 |
| 5 | -10.985 | 2.7 | 1.883 / 40.76 | element 4 |
| 6 | -25.624 | 2.05 | air |  |
| 7 | infinity | 2.05 | air | stop |
| 8 | 25.624 | 2.7 | 1.883 / 40.76 | element 5 |
| 9 | 10.985 | 0.8 | 1.63387 / 23.38 | element 6 |
| 10 | 11.733 | 3.82 | 1.497 / 81.54 | element 7 |
| 11 | -21.275 | 0.65 | air |  |
| 12 | 54.889 | 33.84 | 1.69895 / 30.13 | element 8 |
| 13 | -20.297 | 5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 6 in text.md |
| image | paraxial image from the last surface | object 5 in front of surface 1 | 5 | mm | 0.02 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0003, 0.0069 and 0.0269 (rms) at the
  image.
- The patent prints a focal length of 3183.08. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
