# Telephoto lens with a stepped plastic layer in front, 293 mm, f/2.8

- lens: US5629799A/example-4d
- source: US5629799A
- example: Example 4D in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.1
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Asahi Optical. Fine ring-shaped steps near the front correct the colors, so
that no special glass is needed. The focal length is 293.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 546.07 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 104.7.
- Half field: 2.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.7319 | 0.04 | 1.52249 / 59.8 | steps, diffractive, asphere |
| 2 | 134.989 | 14.76 | 1.51633 / 64.1 |  |
| 3 | -1430.844 | 2.2 | air |  |
| 4 | 113.6 | 11.8 | 1.51633 / 64.1 |  |
| 5 | 525 | 8.98 | air |  |
| 6 | infinity | 5.5 | 1.8061 / 33.3 |  |
| 7 | 178.352 | 50 | air |  |
| 8 | 86.7 | 3 | 1.79952 / 42.2 |  |
| 9 | 42.66 | 14.8 | 1.62041 / 60.3 |  |
| 10 | 496.238 | 10.42 | air |  |
| 11 | -585.886 | 5 | 1.80518 / 25.4 |  |
| 12 | -97.81 | 3.2 | 1.58875 / 51.2 |  |
| 13 | 50.63 | 60.09 | air |  |
| 14 | 96.2 | 6.6 | 1.6968 / 55.5 |  |
| 15 | -80 | 2.7 | 1.53172 / 48.9 |  |
| 16 | 113.576 | 7 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.1 | plate |
| 18 | infinity | 72.4 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.609024E-10 | 4.59518E-14 | 6.528805E-18 | -1.15313E-21 | 1.643804E-25 |

Diffractive terms, in mm of light path at 0.54607 µm:

| surface | C2 | C4 |
|---|---|---|
| 1 | -2.41909E-05 | -8.409478E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.1 | mm | 1.1724 | printed | Table 11D in text.md |
| bf | paraxial focus from the last surface |  | 72.4 | mm | 0.05 | printed | Table 11D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. Each step is one
  wavelength of path. The radius and the terms of the smooth curve were fitted to the printed
  formulas of the steps (the curve is their mean shape), exact to 0.001 µm. C2 and C4 are the
  printed numbers of steps times the wavelength.
- Reading and signs are proven by tracing: the light comes to one point, sharp to a few µm over the
  whole aperture.
- The printed "NA = 2.8" is the F-number.
- The steps are made for 546.07 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
