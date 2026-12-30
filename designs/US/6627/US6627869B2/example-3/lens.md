# Collimator and beam shaper for a blue laser diode, 15.896 by 5.7 mm

- lens: US6627869B2/example-3
- source: US6627869B2
- example: Example 3, in text.md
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
- Entrance pupil diameter 4.4.
- Field: not given. The laser is on the axis.
- Wavelengths: 0.405 um. The main one is 0.405 um.
- Image: surface 5, plane. It is the laser.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 11.668 | 3 | 1.72925 | collimator |
| 2 | sphere | infinity | 7.9193 | air |  |
| 3 | toroid | y: 6.93259, x: 6 | 6 | 1.72925 | beam shaper |
| 4 | toroid | y: -0.359417, x: 0.191947 | 0.2 | air |  |
| 5 | sphere | infinity |  |  | laser |

Materials are given by their refractive index.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.7595541 | 8.786274E-06 | -6.558311E-08 |
| 3 | -1.714594 | -6.643176E-04 | 1.013347E-04 |
| 4 | -4.184836 | 9.444115 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length in the YZ plane (y) |  | 5.7017 | mm | 0.023 | printed | fy of Example 3, in text.md |
| fx | focal length in the XZ plane (x) |  | 15.896 | mm | 0.111 | printed | fx of Example 3, in text.md |
| bf | back focal length |  | 0.2 | mm | 0.01 | printed | WD of Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Check: parallel light over the full width meets the laser within 0.2 um, in both directions.
- The table was read by an AI from the text of the patent and traced before it was taken.
