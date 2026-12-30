# Collimator for a laser diode with a plastic plate against warming

- lens: US6388791B2/example-2-collimator
- source: US6388791B2
- example: Second example, Table 2, light source to turning mirror, in text.md
- type: collimator
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The collimator of a laser scanner, by Hitachi Koki. A cemented lens behind a flat plate makes the
light parallel. The table runs from the laser diode towards the turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.

## System

- Object at a distance of 1.3 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2.4 | 1.498 | plastic plate |
| 2 | infinity | 1.9 | air |  |
| 3 | 5.74 | 8.4 | 1.758 |  |
| 4 | 3.36 | 3.1 | 1.583 |  |
| 5 | -6.47 | 7 | air |  |

Materials are given by their refractive index.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_out | angle between the light that leaves the lens and the axis: it is parallel | ray from the diode with a numerical aperture of 0.3 | 0 | deg | 0.2 | printed | description of the second example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is not given in the text; 0.3 is chosen for drawings and the check.
- Calculated focal length 7.925 mm. The outer rays leave with less than 0.18 degrees to the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
