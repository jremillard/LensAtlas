# Objective lens for optical discs, 1:4, with steps that correct the colors, 2.64 mm, NA 0.55

- lens: US5629799A/example-3
- source: US5629799A
- example: Example 3 in text.md
- type: optical disc objective
- elements: 1
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.64
- wavelength_um: 0.78
- reading: AI

## Description

A lens by Asahi Optical that focuses laser light through the cover of an optical disc. Fine
ring-shaped steps on one surface work as a weak diffractive lens. They correct the change of focus
when the laser changes its color. The focal length is 2.64 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, as the patent prints it. The Abbe number is at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 780 nm, first order. A negative C2 focuses.

## System

- Object at a distance of 11.001 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1375.
- Field: not given in the text.
- Image plane: on the last surface.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51072 | plate |
| 2 | infinity | 1 | air |  |
| 3 | 2.025035 | 2 | 1.53677 | steps, diffractive, asphere |
| 4 | -3.377 | 1.588 | air | asphere |
| 5 | infinity | 1.2 | 1.57346 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -0.429 | -7.350897E-03 | -2.670222E-04 | -5.585277E-05 | -2.156478E-05 | 1.417668E-06 |
| 4 | 0 | 2.768E-02 | -4.261E-03 | 5.157E-04 | -1.94E-05 | 0 |

Diffractive terms, in mm of light path at 0.78 µm:

| surface | C2 | C4 |
|---|---|---|
| 3 | -0.0058812 | -0.00012558 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length of surfaces 3 to 4 |  | 2.64 | mm | 0.01056 | printed | Table 6 in text.md |
| magnification | magnification |  | -0.25 |  | 0.001 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. Each step is one
  wavelength of path. The radius and the terms of the smooth curve were fitted to the printed
  formulas of the steps (the curve is their mean shape), exact to 0.001 µm. C2 and C4 are the
  printed numbers of steps times the wavelength.
- Reading and signs are proven by tracing: the light comes to one point, sharp to a few µm over the
  whole aperture.
- Surfaces 1 and 2 are a glass plate that carries a hologram. The distances to the laser, the plate
  and the disc are not printed. The laser distance here is the one that gives the printed
  magnification -0.250; the plate stands 1 mm before the lens, also a free choice. The whole length
  from laser to picture is then 17.79 mm; the patent prints 17.76 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
