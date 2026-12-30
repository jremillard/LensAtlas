# Relay lens of a rigid endoscope, 8 lenses, NA 0.125

- lens: US10859811B2/example-8
- source: US10859811B2
- example: Example 8 in text.md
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

- Object at a distance of 1.6672 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.125.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8459 | 3.3078 | 1.88815 / 40.76 | element 1 |
| 2 | -6.4323 | 1.1905 | 1.72538 / 34.71 | element 2 |
| 3 | 1.7657 | 0.6553 | air |  |
| 4 | 3.5464 | 0.9993 | 1.51825 / 64.06 | element 3, asphere |
| 5 | 1.5741 | 3.169 | 1.49846 / 81.54 | element 4 |
| 6 | -3.0729 | 0.0948 | air |  |
| 7 | infinity | 0.0948 | air | stop |
| 8 | 3.0729 | 3.169 | 1.49846 / 81.54 | element 5 |
| 9 | -1.5741 | 0.9993 | 1.51825 / 64.06 | element 6 |
| 10 | -3.5464 | 0.6553 | air | asphere |
| 11 | -1.7657 | 1.1905 | 1.72538 / 34.71 | element 7 |
| 12 | 6.4323 | 3.3078 | 1.88815 / 40.76 | element 8 |
| 13 | -3.8459 | 1.6672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 2.1601 | -1.2021E-02 |
| 10 | 2.1601 | 1.2021E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 8 in text.md |
| image | paraxial image from the last surface | object 1.6672 in front of surface 1 | 1.6672 | mm | 0.02 | printed | Example 8 in text.md |
| TL | length from object to image |  | 22.17 | mm | 0.01 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 0.5 and 1 meet within 0.0001, 0.0009 and 0.0050 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
