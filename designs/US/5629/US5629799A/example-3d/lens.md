# Collimator lens for a laser diode with a stepped plastic layer, 10.8 mm, NA 0.2

- lens: US5629799A/example-3d
- source: US5629799A
- example: Example 3D in text.md
- type: collimator
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.8
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Asahi Optical that makes the light of a laser diode parallel. Fine ring-shaped steps on
one surface work as a weak diffractive lens. They correct the change of focus when the laser changes
its color. The focal length is 10.8 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 780 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 4.32.
- Field: not given in the text.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.231 | 2.46 | 1.66959 / 55.3 | asphere |
| 2 | infinity | 0.04 | 1.51653 |  |
| 3 | 126.8681 | 9 | air | steps, diffractive, asphere |
| 4 | infinity | 0.25 | 1.51072 / 64.1 | window of the laser diode |
| 5 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.5933 | 0 | -3.44E-07 | -4.37E-09 |
| 3 | 0 | -3.207321E-05 | -1.901594E-12 | 0 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 |
|---|---|---|
| 3 | -0.0020358 | 1.6536E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 1 to 3 |  | 10.8 | mm | 0.0432 | printed | Table 8D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. The steps are flat, one
  wavelength of path each. At the design wavelength they act like a plane; the curve and the term
  cancel.
- Reading and signs are proven by tracing: the light comes to one point, sharp to a few µm over the
  whole aperture.
- The table runs from the parallel side to the laser diode. The glass plate is the window of the
  diode.
- The distance to the window is printed as 9.000. The focus of the table lies 0.134 mm farther, so
  `d3` is doubtful; the distance is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
