# Collimator for a laser diode with a plastic plate against warming

- lens: US6388791B2/example-3-collimator
- source: US6388791B2
- example: Third example, Table 3, light source to turning mirror, in text.md
- type: collimator
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.78
- reading: AI

## Description

The collimator of a laser scanner, by Hitachi Koki. A glass lens makes the light parallel. A plastic
plate with weak aspheric faces corrects its aberrations. The table runs from the laser diode towards
the turning mirror.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.3.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.3 | 1.498 | plastic plate, asphere |
| 2 | infinity | 2 | air | asphere |
| 3 | -16.7 | 2.9 | 1.758 |  |
| 4 | -4.75 | 14.7 | air |  |

Materials are given by their refractive index.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | -1.16E-02 |
| 2 | 0 | 7.16E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angle_out | angle between the light that leaves the lens and the axis: it is parallel | ray from the diode with a numerical aperture of 0.3 | 0 | deg | 0.2 | printed | description of the third example, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture is not given in the text; 0.3 is chosen for drawings and the check.
- Calculated focal length 7.928 mm. The outer rays leave with less than 0.10 degrees to the axis.
- The radius of surface 3 is printed 1.67 x 10^1 in the main direction and -1.67 x 10^1 in the
  other. The lens is round, and only with the minus sign does the light leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
