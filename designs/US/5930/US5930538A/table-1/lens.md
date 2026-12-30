# Data printing lens for a camera, 1 element, magnification -0.75

- lens: US5930538A/table-1
- source: US5930538A
- example: Table 1 in text.md
- type: relay lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small imaging lens by Asahi (Pentax) from the patent "Data printing device for camera". It prints
the date on the film: a row of seven tiny light emitting diodes is imaged onto the film while it is
being wound. The lens is made of plastic with aspheric faces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.62 from surface 1, in a medium 1.49176 / 57.4.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use a numerical aperture of 0.1
  at the object for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9.64 | air |  |
| 2 | 8.673 | 5 | 1.49176 / 57.4 | element 1 |
| 3 | -3.208 | 8.63 | air | to the film, asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 3 | -1 | 2.76E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.75 |  | 0.003 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface |  | 8.63 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the light emitting surface as surface 1. Here surface 1 is the outer face of its
  cover glass, and the light starts 0.62 mm in front of it, in the plastic of the cover.
- The table was read by an AI from the text of the patent and traced before it was taken.
