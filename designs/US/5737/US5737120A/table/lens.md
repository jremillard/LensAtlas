# Infrared lens that stays sharp in heat and cold, 2 elements with a diffractive surface, f/2

- lens: US5737120A/table
- source: US5737120A
- example: Table
- type: infrared objective
- elements: 2
- surfaces: sphere, even asphere, diffractive
- materials: constant index
- configurations: 1
- object: infinity
- f_number: 2.0
- wavelength_um: 10.0
- reading: AI

## Description

A lens for a heat camera of 9 to 11 micrometers, by Corning. A zinc selenide and a germanium lens
are chosen so that the focus stays in place when the temperature changes. That leaves a color error,
which fine rings on the last surface cancel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent gives all lengths in inches. They are multiplied by 25.4 here.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the wavelength of 10
  µm, first order. At another wavelength λ the path is φ λ / 10. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 74.93.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.53616 | 9.0424 | 2.4065 | zinc selenide |
| 2 | -3616.64504 | 1.016 | air |  |
| 3 | 419.19652 | 4.318 | 4.003 | germanium |
| 4 | 259.7023 | 142.4204 | air | diffractive, asphere |

Materials are indexes at 10 µm: 2.4065 for zinc selenide and 4.003 for germanium.

| surface | K | A6 |
|---|---|---|
| 4 | 3.900477 | 5.163423522768E-13 |

| surface | C2 | C4 |
|---|---|---|
| 4 | -2.3577205E-04 | -7.9544576E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | distance from the last surface to the image | 10 µm | 142.494 | mm | 0.4 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive surface is printed like a hologram: a radius of 1319.4031 inches, a term
  8.248561E-06 and a wavelength of 0.6328 µm. It is read as made with light of 0.6328 µm, so C2 =
  -(10 / 0.6328) / (2 × 1319.4031) and C4 = -(10 / 0.6328) × 8.248561E-06 per inch³. This reading is
  proven: the image distance comes out at 5.607 inches (printed 5.6100), with the opposite sign at
  6.48 and without the rings at 6.01. With the C4 term the light comes to a point within 0.08
  wavelengths, without it within 0.37.
- The aspheric constants are printed without names, 3.900477, 0 and 5.458915E-06. They are read as
  K, A4 and A6.
- The focal length comes out at 152.3 mm, F/2.03 with the printed pupil of 2.95 inches; the text
  says "f-number of 2.0" for 75 mm.
- Field: the detector size is not given.
- The table was read by an AI from the text of the patent and traced before it was taken.
