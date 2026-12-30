# Diffractive lens on a thin plate for 248 nm, focal length 150 mm, bent by its own weight

- lens: US6829091B2/example-2
- source: US6829091B2
- example: Numerical Example 2
- type: lithography, mirrors and lenses
- elements: 2
- surfaces: even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.248
- reading: AI

## Description

A thin plate of fused silica with fine rings that focuses the light of a stepper for making chips.
The plate is 150 mm wide and only 1 mm thick, so it sags under its own weight. A second plate behind
it can take a slightly curved shape that makes good for the sag. This example is the state with sag,
before it is corrected. The plate is bent by up to 7.6 um. By Canon.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 248 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 248 nm, first order, so in radians 2π φ / 0.000248. A negative C2 focuses.
  The patent numbers the terms a1 to a4. Here the number is the power of r.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: 150 mm diameter at the stop.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -302396.4251 | 1 | 1.508456 | fused silica, phase plate on this face, asphere |
| 2 | -302396.4251 | 4.992416 | air | asphere |
| 3 | infinity | 10 | 1.508456 | fused silica, correction plate |
| 4 | infinity | 137.7157 | air |  |

Materials are the index at 248 nm.

| surface | K | A4 |
|---|---|---|
| 1 | -1 | 5.4246E-11 |
| 2 | -1 | 5.4246E-11 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 1 | -3.3333333E-03 | 3.59917E-08 | -7.4132E-13 | 1.40112E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| spherical | focus of the rays at the rim minus focus near the axis | ray height 75 mm | 0 | mm | 0.03 | printed | text (42): the sag makes the spherical aberration worse, FIG. 7B |

## Printed but not compared

- Spherical aberration: only as a curve in FIG. 7.

## Notes

- Correction: the coefficient a1 is printed as -0.00333, rounded to three digits. Used here:
  -0.0033333333, which is 1/300. With the printed number the rim focuses 0.059 mm farther than the
  middle in example 1, with 1/300 only 0.0014 mm, and all rays up to 75 mm meet within 0.0023 mm.
- The radius of the plate of 75 mm is from text (17). The distance to the image is not printed: the
  last thickness is the calculated focus.
- The shape of the bent plate is the printed one: a radius of -302396.4 mm and an r⁴ term on both
  faces. The space behind it is 0.0076 mm smaller than in example 1.
- The rays meet within 0.014 mm along the axis, six times worse than in example 1.
- Left out: Numerical Example 3, in which an asphere on surface 3 makes good for the sag. With its
  printed terms the focus of the rim is 0.107 mm off, worse than without them, for both signs of the
  terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
