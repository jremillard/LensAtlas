# Collimator and beam shaper for a blue laser diode, 14 by 7 mm

- lens: US6627869B2/example-1
- source: US6627869B2
- example: Example 1, in text.md
- type: laser beam shaper
- elements: 2
- surfaces: even asphere, sphere, toroid or cylinder
- materials: refractive index
- configurations: 1
- object: infinity
- wavelength_um: 0.405
- reading: AI

## Description

The light of a laser diode spreads much more in one direction than in the other. This small block
with a different curvature in both directions stands close to the diode and makes the beam round,
and the aspheric lens behind it makes it parallel. By Matsushita, for the head of a drive for blue
discs. The table runs against the light, from the parallel beam to the laser, as in the patent.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- y is the direction in which the light of the laser spreads most, x the other one (Y and X in the
  patent).
- Toroid: the first radius is in the YZ plane, the second in the XZ plane. The terms of the aspheric
  table are for the YZ plane, with r = y.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Refractive index is at 405 nm, the wavelength of the laser.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.84.
- Field: not given. The laser is on the axis.
- Wavelengths: 0.405 um. The main one is 0.405 um.
- Image: surface 5, plane. It is the laser.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 9.98272 | 2.5 | 1.62392 | collimator |
| 2 | sphere | infinity | 10.96 | air |  |
| 3 | toroid | y: -3.20484, x: 3.5 | 2 | 1.55883 | beam shaper |
| 4 | toroid | y: -1.0411, x: 1.5 | 1.5 | air |  |
| 5 | sphere | infinity |  |  | laser |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.6978976 | 1.260299E-05 | -1.283053E-08 |
| 3 | 3.133788 | -0.03323128 | 0.05346506 |
| 4 | -1.581877 | 0.07019697 | 0.00355592 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | back focal length |  | 1.5 | mm | 0.01 | printed | WD of Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: parallel light over the full width meets the laser within 0.1 um, in both directions.
- The patent prints fx = 14 and fy = 7. The lens has 16.00 and 8.00 with the printed numbers; the
  ratio of 2 is the same. The collimator is that of example 2, where 16 mm is right.
- The sixth-order term of the collimator is printed "-0.1283053x10^7". It is taken as 10^-7, as in
  example 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
