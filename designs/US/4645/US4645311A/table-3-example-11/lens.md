# Laser scanning objective of three lenses, f = 10 mm, table 3, example 11

- lens: US4645311A/table-3-example-11
- source: US4645311A
- example: Table 3, Example 11, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- wavelength_um: 0.8
- reading: AI

## Description

A small lens that focuses a laser beam to a tiny spot, for reading optical discs, by Rodenstock. It
has three single lenses, the first with one aspheric surface. The patent sets all focal lengths to
10; real ones are 3 to 15 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is as printed, without a wavelength.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.67 | 3.5 | 1.61 | asphere |
| 2 | -35.03 | 6.91 | air |  |
| 3 | 16.67 | 2.5 | 1.51 |  |
| 4 | -21.4 | 0.2 | air |  |
| 5 | 12.5 | 2 | 1.51 |  |
| 6 | -62.16 | 3 | air |  |

The number in the material column is the index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.35E-04 | -4.18E-07 | -6.85E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | text: f is 10 in all tables |
| bf | distance from the last surface to the paraxial image, object at infinity |  | 3 | mm | 0.1 | printed | table, s' |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the text says that these lenses have numerical apertures of 0.3 to 0.7 and uses 0.45 in
  FIG. 3. At 0.45 the rays up to the edge meet the axis within 0.0028.
- Wavelength: the text names 790 to 810 nm as an example. The indices are printed without a
  wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
