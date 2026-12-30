# Viewfinder with a mask in the prism, 0.6 times

- lens: US5521761A/embodiment-2
- source: US5521761A
- example: Second embodiment, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.42
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder for a compact camera with a real image inside, by Olympus. The image lies on or near a
prism face, where the frame is. Prisms are given as plane blocks of glass.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 28.42 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.0083 | 2.5 | 1.61484/51.17 |  |
| 2 | -9.9174 | 0.2 | air | asphere |
| 3 | 30.8893 | 5.6 | 1.74950/35.27 |  |
| 4 | -10.0109 | 0.2 | air | asphere |
| 5 | infinity | 22 | 1.62292/58.14 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.8 | air |  |
| 8 | infinity | 29 | 1.81600/46.62 |  |
| 9 | -73.5581 | 2.075 | air |  |
| 10 | 39.0398 | 3.3 | 1.74950/35.27 | asphere |
| 11 | -32.1966 | 16.763 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4873 | 7.0474E-05 | 2.5272E-06 | 1.0154E-08 | -1.6886E-10 |
| 4 | -1.0245 | 8.5657E-06 | 2.9072E-09 | 6.0685E-09 | -3.0638E-11 |
| 10 | 0 | -9.3195E-06 | -3.0373E-08 | -7.9707E-11 | 3.2333E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.6 |  | 0.006 | printed | Second embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.600; the light reaches the eye with -0.38
  diopters.
- The patent gives the conic P = 1 + K. Plane surfaces are printed with the radius 9999.
- The table was read by an AI from the text of the patent and traced before it was taken.
