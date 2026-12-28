# Infrared lens, 3 elements, 100 mm, f/1.5

- lens: US5251063A/table-4
- source: US5251063A
- example: table 4 of the patent
- type: infrared lens
- elements: 3
- surfaces: sphere, conic
- materials: infrared materials
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.5
- half_field_deg: 5
- wavelength_um: 9, 8, 12
- reading: AI

## Description

A fast three-element lens for 8 to 12 um with the stop behind it, from the patent "Large-aperture
three-lens objective with aspherical-surfaces".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z.
- Conic and asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and
  r is the distance from the axis. K = 0 is a sphere.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter 66.66666.
- The light fills the paraxial entrance pupil. Rays are not aimed at the stop.
- Fields, field angle in deg, in y: 0, 3.5, 5.
- Wavelengths: 9, 8, 12 um. The main one is 9 um.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.24548 | 7.47307 | GERMANIUM | conic |
| 2 | 65.75754 | 17 | air |  |
| 3 | -670.00482 | 5.63758 | ZNSE | conic |
| 4 | -1105.21495 | 52.44256 | air |  |
| 5 | 74.24877 | 6.55532 | GERMANIUM | conic |
| 6 | 89.57195 | 4 | air |  |
| 7 | infinity | 50.38182 | air | stop |
| 8 | infinity |  |  | image |

| surface | K |
|---|---|
| 1 | -0.06463 |
| 3 | -91.2163 |
| 5 | -0.37256 |

| material | 9 um | 8 um | 12 um |
|---|---|---|---|
| GERMANIUM | 4.0042 | 4.0056 | 4.0019 |
| ZNSE | 2.4122 | 2.41726 | 2.39296 |

Refractive index at each wavelength, as printed in the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.000 | mm | 0.4 | printed | table 4A |
| fno | focal length over entrance pupil diameter |  | 1.5 |  | 0.006 | printed | table 4A |
| strehl_9_0 | Strehl ratio | 9 um, 0 deg | 0.957 |  | 0.015 | printed | table 4A |
| strehl_8_0 | Strehl ratio | 8 um, 0 deg | 0.997 |  | 0.015 | printed | table 4A |
| strehl_12_0 | Strehl ratio | 12 um, 0 deg | 0.997 |  | 0.015 | printed | table 4A |
| strehl_9_3p5 | Strehl ratio | 9 um, 3.5 deg | 0.948 |  | 0.015 | printed | table 4A |
| strehl_8_3p5 | Strehl ratio | 8 um, 3.5 deg | 0.959 |  | 0.015 | printed | table 4A |
| strehl_12_3p5 | Strehl ratio | 12 um, 3.5 deg | 0.984 |  | 0.015 | printed | table 4A |
| strehl_9_5 | Strehl ratio | 9 um, 5 deg | 0.928 |  | 0.015 | printed | table 4A |
| strehl_8_5 | Strehl ratio | 8 um, 5 deg | 0.772 |  | 0.015 | printed | table 4A |
| strehl_12_5 | Strehl ratio | 12 um, 5 deg | 0.922 |  | 0.015 | printed | table 4A |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- The patent does not say how the beam is limited off the axis. The definition is the one of table 3.
  If the stop is filled exactly instead, the Strehl ratio at 8 um and 5 degrees becomes 0.04 higher.
- A second AI compared the numbers with the source and corrected: tolerance of the
  focal length (0.4 instead of 0.51), because the patent prints 100.000; how the beam is limited,
  which was missing.
