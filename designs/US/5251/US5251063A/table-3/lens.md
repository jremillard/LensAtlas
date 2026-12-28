# Infrared lens, 3 elements, 100 mm, f/1.2

- lens: US5251063A/table-3
- source: US5251063A
- example: table 3 of the patent
- type: infrared lens
- elements: 3
- surfaces: sphere, conic
- materials: infrared materials
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.2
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
- Entrance pupil diameter 83.33334.
- The light fills the paraxial entrance pupil. Rays are not aimed at the stop.
- Fields, field angle in deg, in y: 0, 3.5, 5.
- Wavelengths: 9, 8, 12 um. The main one is 9 um.
- Image: surface 8, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.01694 | 7.47307 | GERMANIUM | conic |
| 2 | 71.50233 | 27 | air |  |
| 3 | -517.42425 | 5.63758 | ZNSE | conic |
| 4 | -743.63318 | 52.44256 | air |  |
| 5 | 85.02567 | 6.55532 | GERMANIUM | conic |
| 6 | 112.7474 | 6.74923 | air |  |
| 7 | infinity | 50.38182 | air | stop |
| 8 | infinity |  |  | image |

| surface | K |
|---|---|
| 1 | -0.06772 |
| 3 | -16.82474 |
| 5 | -0.28703 |

| material | 9 um | 8 um | 12 um |
|---|---|---|---|
| GERMANIUM | 4.0042 | 4.0056 | 4.0019 |
| ZNSE | 2.4122 | 2.41726 | 2.39296 |

Refractive index at each wavelength, as printed in the patent.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100.000 | mm | 0.4 | printed | table 3A |
| fno | focal length over entrance pupil diameter |  | 1.2 |  | 0.006 | printed | table 3A |
| strehl_9_0 | Strehl ratio | 9 um, 0 deg | 0.757 |  | 0.015 | printed | table 3A |
| strehl_8_0 | Strehl ratio | 8 um, 0 deg | 0.962 |  | 0.015 | printed | table 3A |
| strehl_12_0 | Strehl ratio | 12 um, 0 deg | 0.953 |  | 0.015 | printed | table 3A |
| strehl_9_3p5 | Strehl ratio | 9 um, 3.5 deg | 0.82 |  | 0.015 | printed | table 3A |
| strehl_8_3p5 | Strehl ratio | 8 um, 3.5 deg | 0.897 |  | 0.015 | printed | table 3A |
| strehl_12_3p5 | Strehl ratio | 12 um, 3.5 deg | 0.958 |  | 0.015 | printed | table 3A |
| strehl_9_5 | Strehl ratio | 9 um, 5 deg | 0.789 |  | 0.015 | printed | table 3A |
| strehl_8_5 | Strehl ratio | 8 um, 5 deg | 0.489 |  | 0.015 | printed | table 3A |
| strehl_12_5 | Strehl ratio | 12 um, 5 deg | 0.759 |  | 0.015 | printed | table 3A |

## Printed but not compared

- Other numbers and plots: see the source.

## Notes

- The patent does not say how the beam is limited off the axis. If the stop is filled exactly instead,
  the off-axis Strehl ratios at 9 and 8 um become 0.04 to 0.07 higher than printed.
- The numbers were typed in by an AI from the patent's tables and checked by tracing rays.
- A second AI compared the numbers with the source and corrected: tolerance of the
  focal length (0.4 instead of 0.51), because the patent prints 100.000.
