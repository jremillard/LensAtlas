# Relay lens of a rigid endoscope, 8 lenses, NA 0.1

- lens: US10859811B2/example-1
- source: US10859811B2
- example: Example 1 in text.md
- type: relay lens, endoscope
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.1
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

- Object at a distance of 1.692 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1.
- Field: object heights up to 1.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3492 | 3.4484 | 1.88815 / 40.76 | element 1 |
| 2 | -2.3878 | 0.9814 | 1.67718 / 38.15 | element 2 |
| 3 | 1.5712 | 0.6227 | air |  |
| 4 | 2.8873 | 3.5804 | 1.49846 / 81.54 | element 3 |
| 5 | -1.6244 | 0.6768 | 1.51825 / 64.14 | element 4 |
| 6 | -3.3614 | 0.1692 | air |  |
| 7 | infinity | 0.1692 | air | stop |
| 8 | 3.3614 | 0.6768 | 1.51825 / 64.14 | element 5 |
| 9 | 1.6244 | 3.5804 | 1.49846 / 81.54 | element 6 |
| 10 | -2.8873 | 0.6227 | air |  |
| 11 | -1.5712 | 0.9814 | 1.67718 / 38.15 | element 7 |
| 12 | 2.3878 | 3.4484 | 1.88815 / 40.76 | element 8 |
| 13 | -4.3492 | 1.692 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.002 | printed | Example 1 in text.md |
| image | paraxial image from the last surface | object 1.692 in front of surface 1 | 1.692 | mm | 0.02 | printed | Example 1 in text.md |
| TL | length from object to image |  | 22.34 | mm | 0.01 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index 1.66718 for surface 11. It is 1.67718, as for surface 2: the lens is
  symmetric, and only then the magnification is -1 and the image lies at the printed 1.692 (with
  1.66718 at 1.593).
- Example 2 of the patent has the same table with a numerical aperture of 0.0794.
- Beams from object heights 0, 0.5 and 1 meet within 0.0007, 0.0010 and 0.0045 (rms) at the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
