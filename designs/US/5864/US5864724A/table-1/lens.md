# Data printing lens for a camera, 2 elements, magnification -1.08

- lens: US5864724A/table-1
- source: US5864724A
- example: Table 1 in text.md
- type: relay lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.08
- wavelength_um: 0.5876
- reading: AI

## Description

A pair of small plastic lenses by Asahi (Pentax) from the patent "Data printing device for camera".
It prints the date on the film: a row of seven tiny light emitting diodes is imaged onto the film
while it is being wound. This table is for normal pictures.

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
| 1 | infinity | 0.7 | air |  |
| 2 | infinity | 6 | 1.49176 / 57.4 | element 1 |
| 3 | -4.2 | 6.39 | air |  |
| 4 | 3.349 | 7.08 | 1.49176 / 57.4 | element 2, asphere |
| 5 | -10.724 | 4.57 | air | to the film, asphere |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 4 | 0 | -3.037E-03 |
| 5 | 0 | -7.757E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1.08 |  | 0.00432 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface |  | 4.57 | mm | 0.05 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent counts the light emitting surface as surface 1. Here surface 1 is the outer face of its
  cover glass, and the light starts 0.62 mm in front of it, in the plastic of the cover.
- The table was read by an AI from the text of the patent and traced before it was taken.
