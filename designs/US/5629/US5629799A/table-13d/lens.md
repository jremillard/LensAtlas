# Telephoto lens with a stepped filter in front, 293 mm, f/2.8

- lens: US5629799A/table-13d
- source: US5629799A
- example: Table 13D in text.md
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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8 | 1.51633 / 64.1 | plate |
| 2 | infinity | 0.04 | 1.52249 / 59.8 |  |
| 3 | 10842.15 | 2 | air | steps, diffractive, asphere |
| 4 | 135.029 | 14.8 | 1.51633 / 64.1 |  |
| 5 | -1430.844 | 2 | air |  |
| 6 | 113.6 | 11.8 | 1.51633 / 64.1 |  |
| 7 | 525 | 8.98 | air |  |
| 8 | infinity | 5.5 | 1.8061 / 33.3 |  |
| 9 | 178.352 | 50 | air |  |
| 10 | 86.7 | 3 | 1.79952 / 42.2 |  |
| 11 | 42.66 | 14.8 | 1.62041 / 60.3 |  |
| 12 | 496.238 | 10.42 | air |  |
| 13 | -585.886 | 5 | 1.80518 / 25.4 |  |
| 14 | -97.81 | 3.2 | 1.58875 / 51.2 |  |
| 15 | 50.63 | 60.09 | air |  |
| 16 | 96.2 | 6.6 | 1.6968 / 55.5 |  |
| 17 | -80 | 2.7 | 1.53172 / 48.9 |  |
| 18 | 113.576 | 7 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 | plate |
| 20 | infinity | 72.689 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.571812E-09 | -4.171596E-22 |

Diffractive terms, in mm of light path at 0.54607 µm:

| surface | C2 | C4 |
|---|---|---|
| 3 | -2.41909E-05 | -8.245657E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.1 | mm | 1.2 | printed | Table 11D in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stepped surface is entered as a smooth curve with a diffractive term. The steps are flat, one
  wavelength of path each. At the design wavelength they act like a plane; the curve and the term
  cancel.
- Reading and signs are proven by tracing: the light comes to one point, sharp to a few µm over the
  whole aperture.
- A changed form of example 4D: the stepped layer sits on a flat filter in front, and the front lens
  is normal.
- The patent prints no own values for it, "the same aberrations" as example 4D. The focal length
  comes out as 293.4 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
