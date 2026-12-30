# Collimator and beam shaper for a blue laser diode, 16 by 10.7 mm

- lens: US6627869B2/example-4
- source: US6627869B2
- example: Example 4, in text.md
- type: laser beam shaper
- elements: 2
- surfaces: even asphere, toroid or cylinder, sphere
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
- Entrance pupil diameter 4.4.
- Field: not given. The laser is on the axis.
- Wavelengths: 0.405 um. The main one is 0.405 um.
- Image: surface 5, plane. It is the laser.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 10.76 | 2 | 1.61735 | collimator |
| 2 | even asphere | -111.91 | 10.06 | air |  |
| 3 | toroid | y: 7.82872, x: 3.8 | 3 | 1.62392 | beam shaper |
| 4 | toroid | y: -11.99091, x: 1.186324 | 1.5 | air |  |
| 5 | sphere | infinity |  |  | laser |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.7866449 | 6.845704E-06 | 1.090476E-07 |
| 2 | 10.89531 | 6.774711E-06 | 2.132815E-07 |
| 3 | -6.302197 | -0.001670735 | 2.57729E-04 |
| 4 | 150.2921 | -0.01123077 | 0.01684702 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane (y) |  | 10.6667 | mm | 0.043 | printed | fy of Example 4, in text.md |
| fx | focal length in the XZ plane (x) |  | 16 | mm | 0.112 | printed | fx of Example 4, in text.md |
| bf | back focal length |  | 1.5 | mm | 0.01 | printed | WD of Example 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: parallel light over the full width meets the laser within 0.7 um, in both directions.
- The terms of the second face of the collimator are printed "0.2132815x10^6" under the name of the
  first. They are taken as 10^-6 on the second face; with that the light is sharp at the laser.
- The table was read by an AI from the text of the patent and traced before it was taken.
