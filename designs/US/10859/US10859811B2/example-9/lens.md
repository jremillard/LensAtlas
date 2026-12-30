# Relay lens of a rigid endoscope, 8 lenses, NA 0.125

- lens: US10859811B2/example-9
- source: US10859811B2
- example: Example 9 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.125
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

- Object at a distance of 1.5203 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.125.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0823 | 2.971 | 1.88815 / 40.76 | element 1 |
| 2 | -3.2361 | 1.48 | 1.61669 / 44.27 | element 2 |
| 3 | 1.9643 | 0.8708 | air |  |
| 4 | 3.752 | 3.705 | 1.49846 / 81.54 | element 3, asphere |
| 5 | -2.0323 | 0.6446 | 1.61669 / 44.27 | element 4 |
| 6 | -3.4301 | 0.0941 | air |  |
| 7 | infinity | 0.0941 | air | stop |
| 8 | 3.4301 | 0.6446 | 1.61669 / 44.27 | element 5 |
| 9 | 2.0323 | 3.705 | 1.49846 / 81.54 | element 6 |
| 10 | -3.752 | 0.8708 | air | asphere |
| 11 | -1.9643 | 1.48 | 1.61669 / 44.27 | element 7 |
| 12 | 3.2361 | 2.971 | 1.88815 / 40.76 | element 8 |
| 13 | -5.0823 | 1.5203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0.7292 | -4.0535E-03 |
| 10 | 0.7292 | 4.0535E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 9 in text.md |
| image | paraxial image from the last surface | object 1.5203 in front of surface 1 | 1.5203 | mm | 0.02 | printed | Example 9 in text.md |
| TL | length from object to image |  | 22.57 | mm | 0.01 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 0.5 and 1 meet within 0.0000, 0.0009 and 0.0041 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
