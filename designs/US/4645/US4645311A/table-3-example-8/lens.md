# Laser scanning objective of three lenses, f = 10 mm, table 3, example 8

- lens: US4645311A/table-3-example-8
- source: US4645311A
- example: Table 3, Example 8, in text.md
- type: optical disc lens or collimator
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 10
- magnification: -0.254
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

- Object at a distance of 37.81805 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.46 | 3.5 | 1.61 | asphere |
| 2 | -14.17 | 7.76 | air |  |
| 3 | 16.67 | 2.5 | 1.51 |  |
| 4 | -23.48 | 0.2 | air |  |
| 5 | 12.5 | 2 | 1.51 |  |
| 6 | -39.96 | 4.5 | air |  |

The number in the material column is the index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -20 | -1.49E-04 | -1.07E-06 | 6.69E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.04 | printed | text: f is 10 in all tables |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints 20.46 for the first radius. With 28.46 the focal length is 10.00
  instead of 10.13, the magnification -0.254 as in the other examples of the table, and the rays
  meet within 0.007 instead of 0.3.
- Object distance and magnification: not printed. They are calculated so that the paraxial image
  lies at the printed distance s'. Nearly all lenses of Tables 2 and 3 give a magnification of -0.25
  in this way, and the text gives 0 to -1 as the range.
- Aperture: the text says that these lenses have numerical apertures of 0.3 to 0.7 and uses 0.45 in
  FIG. 3. At 0.45 the rays up to the edge meet the axis within 0.0065.
- Wavelength: the text names 790 to 810 nm as an example. The indices are printed without a
  wavelength.
- The table was read by an AI from the text of the patent and traced before it was taken.
