# Relay lens of a rigid endoscope, 8 lenses, NA 0.1546

- lens: US10859811B2/example-5
- source: US10859811B2
- example: Example 5 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1546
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

- Object at a distance of 1.8167 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1546.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5954 | 5.0378 | 2.01169 / 28.27 | element 1 |
| 2 | -3.296 | 2.2706 | 1.62409 / 36.26 | element 2 |
| 3 | 3.9954 | 1.5727 | air |  |
| 4 | 3.6196 | 4.876 | 1.43985 / 94.93 | element 3, asphere |
| 5 | -2.6864 | 0.4529 | 1.69979 / 55.53 | element 4 |
| 6 | -5.0412 | 0.6291 | air |  |
| 7 | infinity | 0.6291 | air | stop |
| 8 | 5.0412 | 0.4529 | 1.69979 / 55.53 | element 5 |
| 9 | 2.6864 | 4.876 | 1.43985 / 94.93 | element 6 |
| 10 | -3.6196 | 1.5727 | air | asphere |
| 11 | -3.9954 | 2.2706 | 1.62409 / 36.26 | element 7 |
| 12 | 3.296 | 5.0378 | 2.01169 / 28.27 | element 8 |
| 13 | -19.5954 | 1.8167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0.0343 | -2.8223E-03 |
| 10 | 0.0343 | 2.8223E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 5 in text.md |
| image | paraxial image from the last surface | object 1.8167 in front of surface 1 | 1.8167 | mm | 0.02 | printed | Example 5 in text.md |
| TL | length from object to image |  | 33.31 | mm | 0.01 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 0.5 and 1 meet within 0.0001, 0.0019 and 0.0121 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
