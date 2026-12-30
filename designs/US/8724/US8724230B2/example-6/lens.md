# Endoscope objective, 5 elements, 0.975 mm

- lens: US8724230B2/example-6
- source: US8724230B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.975
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Endoscope objective optical
system". It has 5 elements and one aspheric surface. The focal length is 0.975 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.933 from surface 1. For close-up observation it is 2.927.
- Stop: surface 5.
- Aperture: 0.216 mm diameter at the stop.
- Field: object heights up to 5.721.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.223 | 1.768 / 71.7 | element 1 |
| 2 | 0.83 | 0.404 | air |  |
| 3 | -1.873 | 0.263 | 1.883 / 40.8 | element 2, asphere |
| 4 | -1.845 | 0.062 | air |  |
| 5 | infinity | 0.023 | air | stop |
| 6 | infinity | 0.306 | air |  |
| 7 | infinity | 0.701 | 1.883 / 40.8 | element 3 |
| 8 | -1.124 | 0.046 | air |  |
| 9 | 3.064 | 0.751 | 1.518 / 58.9 | element 4 |
| 10 | -0.894 | 0.231 | 1.923 / 18.9 | element 5 |
| 11 | -3.183 | 0.738 | air |  |
| 12 | infinity | 0.239 | 1.523 / 58.6 |  |
| 13 | infinity | 0.023 | air |  |
| 14 | infinity | 0.239 | 1.51 / 75 |  |
| 15 | infinity | 0.038 | air |  |
| 16 | infinity | 0.385 | 1.516 / 64.1 |  |
| 17 | infinity | 0.015 | 1.51 / 64.1 |  |
| 18 | infinity | 0.5 | 1.506 / 50.2 |  |
| 19 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 24.858 | -7.01E-01 | 1.8219E+01 | -8.5837E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.975 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object height is the radius printed for the object surface.
- The stop is printed as 0.108. The text calls it an inside diameter, but only as a radius it gives
  the effective F-number: 7.7 is calculated here, and 7.9 is printed for example 4, which has the
  same stop.
- The meniscus lens (surfaces 3 and 4) can be taken out of the beam. The focal length is the one
  with the meniscus, for an object at infinity.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
