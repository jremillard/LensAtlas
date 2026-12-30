# Relay lens of a rigid endoscope, 8 lenses, NA 0.1246

- lens: US10859811B2/example-4
- source: US10859811B2
- example: Example 4 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1246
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

## System

- Object at a distance of 1.3469 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1246.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5824 | 3.8133 | 2.01169 / 28.27 | element 1 |
| 2 | -4.3058 | 0.6304 | 1.62409 / 36.26 | element 2 |
| 3 | 2.0846 | 0.4326 | air |  |
| 4 | 3.3001 | 4.594 | 1.43985 / 94.93 | element 3 |
| 5 | -1.6484 | 0.3877 | 1.51825 / 64.14 | element 4 |
| 6 | -2.8785 | 0.0852 | air |  |
| 7 | infinity | 0.0852 | air | stop |
| 8 | 2.8785 | 0.3877 | 1.51825 / 64.14 | element 5 |
| 9 | 1.6484 | 4.594 | 1.43985 / 94.93 | element 6 |
| 10 | -3.3001 | 0.4326 | air |  |
| 11 | -2.0846 | 0.6304 | 1.62409 / 36.26 | element 7 |
| 12 | 4.3058 | 3.8133 | 2.01169 / 28.27 | element 8 |
| 13 | -5.5824 | 1.3469 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 4 in text.md |
| image | paraxial image from the last surface | object 1.3469 in front of surface 1 | 1.3469 | mm | 0.02 | printed | Example 4 in text.md |
| TL | length from object to image |  | 22.58 | mm | 0.01 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams from object heights 0, 0.5 and 1 meet within 0.0004, 0.0021 and 0.0081 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
