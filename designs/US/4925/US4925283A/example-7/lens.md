# Aspheric and flat disc lens, 4 mm

- lens: US4925283A/example-7
- source: US4925283A
- example: Example 7
- type: optical disc lens or collimator
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.0
- wavelength_um: 0.78
- reading: AI

## Description

A single glass lens for optical disc drives. The face towards the laser is aspheric, the other is
flat, so the lens is easy to make and to mount. The glass has a high index and little dispersion, so
the focus stays in place when the laser changes its wavelength between reading and writing. From
Alps Electric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3 | 2.2 | 1.75 | asphere |
| 2 | infinity | 1.9785 | air | working distance, not printed |
| 3 | infinity | 1.2 | 1.57 | disc, not printed |

Materials are the index alone.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.208312 | -1.46773E-03 | -1.30142E-04 | -7.69152E-06 | -1.33531E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.016 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the disc. A plate of 1.2 mm with the index 1.57 (polycarbonate) is
  added; without it the path difference is 1.4 waves, with it below 0.01.
- The working distance is not printed. It is calculated so that the light comes to its focus on the
  far side of the disc.
- The aperture is not printed. A numerical aperture of 0.5 was used to test the lens.
- The exponent of C is printed as "10^31 5". It is read as 10^-5.
- The table was read by an AI from the text of the patent and traced before it was taken.
