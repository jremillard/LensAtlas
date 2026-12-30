# Relay lens of a rigid endoscope, 8 lenses, NA 0.14

- lens: US11079588B2/example-8
- source: US11079588B2
- example: Example 8 in text.md
- type: relay lens, endoscope
- elements: 8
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
patent "Relay optical system, and optical system for rigid endoscope and rigid endoscope using the
same". Long rod-like lenses fill most of the tube, so that much light gets through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.33 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.14.
- Field: object heights up to 2.955.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.247 | 27.82 | 1.58913 / 61.14 | element 1 |
| 2 | infinity | 3.23 | air |  |
| 3 | 21.047 | 3.3 | 1.43875 / 94.93 | element 2 |
| 4 | -9.083 | 0.8 | 1.6206 / 25.97 | element 3 |
| 5 | -8.632 | 4.46 | 1.80625 / 40.91 | element 4, asphere |
| 6 | -16.312 | 3.91 | air |  |
| 7 | infinity | 3.91 | air | stop |
| 8 | 16.312 | 4.46 | 1.80625 / 40.91 | element 5 |
| 9 | 8.632 | 0.8 | 1.6206 / 25.97 | element 6, asphere |
| 10 | 9.083 | 3.3 | 1.43875 / 94.93 | element 7 |
| 11 | -21.047 | 3.23 | air |  |
| 12 | infinity | 27.82 | 1.58913 / 61.14 | element 8 |
| 13 | -18.247 | 5.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -3.54882E-05 | 4.06157E-07 | 2.27961E-09 |
| 9 | 0 | 3.54882E-05 | -4.06157E-07 | -2.27961E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 8 in text.md |
| image | paraxial image from the last surface | object 5.33 in front of surface 1 | 5.33 | mm | 0.02 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 1.4775 and 2.955 meet within 0.0016, 0.0050 and 0.0244 (rms) at the
  image.
- The patent prints a focal length of 3306.71. The lens is nearly afocal, so this number says
  little; it belongs to the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
