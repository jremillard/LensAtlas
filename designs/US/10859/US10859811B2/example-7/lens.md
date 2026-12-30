# Relay lens of a rigid endoscope, 8 lenses, NA 0.13

- lens: US10859811B2/example-7
- source: US10859811B2
- example: Example 7 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.13
- wavelength_um: 0.5461
- reading: AI

## Description

Relay lens for the tube of a rigid endoscope. It images the small picture made by the objective once
more, in the same size and upside down, further along the tube. By OLYMPUS CORPORATION, from the
patent "Relay optical system and rigid endoscope using the same". Long rod-like lenses fill most of
the tube, so that much light gets through.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1.7893 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.13.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.335 | 4.799 | 2.01169 / 28.27 | element 1 |
| 2 | -3.8708 | 2.1366 | 1.62409 / 36.26 | element 2 |
| 3 | 4.092 | 1.5293 | air |  |
| 4 | 3.9257 | 5.0818 | 1.43985 / 94.93 | element 3, asphere |
| 5 | -2.618 | 0.5884 | 1.65425 / 58.55 | element 4 |
| 6 | -4.8779 | 0.7316 | air |  |
| 7 | infinity | 0.7316 | air | stop |
| 8 | 4.8779 | 0.5884 | 1.65425 / 58.55 | element 5 |
| 9 | 2.618 | 5.0818 | 1.43985 / 94.93 | element 6 |
| 10 | -3.9257 | 1.5293 | air | asphere |
| 11 | -4.092 | 2.1366 | 1.62409 / 36.26 | element 7 |
| 12 | 3.8708 | 4.799 | 2.01169 / 28.27 | element 8 |
| 13 | -15.335 | 1.7893 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0.5062 | -3.3438E-03 |
| 10 | 0.5062 | 3.3438E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 7 in text.md |
| image | paraxial image from the last surface | object 1.7893 in front of surface 1 | 1.7893 | mm | 0.02 | printed | Example 7 in text.md |
| TL | length from object to image |  | 33.31 | mm | 0.01 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 0.5 and 1 meet within 0.0002, 0.0010 and 0.0035 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
