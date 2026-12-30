# Viewfinder with a mask in the prism, 0.5 times

- lens: US5521761A/embodiment-5
- source: US5521761A
- example: Fifth embodiment, in text.md
- type: viewfinder
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.97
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
- Half field: 27.97 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.5533 | 2 | 1.68893/31.08 |  |
| 2 | -5.5765 | 0.2 | air |  |
| 3 | 75.6162 | 4 | 1.58313/59.36 |  |
| 4 | -8.1285 | 0.2 | air | asphere |
| 5 | 222.72 | 2.8 | 1.48749/70.20 |  |
| 6 | -15.4275 | 0.4 | air |  |
| 7 | infinity | 17.196 | 1.53192/48.90 |  |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 29.08 | 1.76200/40.10 |  |
| 11 | -33.1376 | 2.05 | air |  |
| 12 | 32.763 | 4 | 1.69350/53.23 |  |
| 13 | -14.7406 | 0.9 | 1.68893/31.08 |  |
| 14 | -72.6081 | 13.912 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 2.2229E-04 | 2.6119E-06 | -2.2014E-09 | 8.9307E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Fifth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.500; the light reaches the eye with -0.42
  diopters.
- The patent gives the conic P = 1 + K. Plane surfaces are printed with the radius 9999.
- The table was read by an AI from the text of the patent and traced before it was taken.
