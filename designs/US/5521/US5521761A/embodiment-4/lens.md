# Viewfinder with a mask in the prism, 0.6 times

- lens: US5521761A/embodiment-4
- source: US5521761A
- example: Fourth embodiment, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.92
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
- Half field: 27.92 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.621 | 2.436 | 1.68893/31.08 |  |
| 2 | -7.0294 | 0.2 | air |  |
| 3 | 24.6662 | 6.578 | 1.67790/55.33 |  |
| 4 | -9.9903 | 0.2 | air | asphere |
| 5 | infinity | 22.2 | 1.58913/61.18 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | infinity | 29.3 | 1.81600/46.62 |  |
| 9 | -49.5007 | 1.865 | air |  |
| 10 | 42.4019 | 3.4 | 1.67790/55.33 |  |
| 11 | -31.7659 | 16.2 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.4377 | 2.1644E-05 | 5.6855E-07 | -1.0036E-09 | -2.0474E-11 |
| 11 | 0 | 1.1614E-05 | -1.3477E-07 | 2.6524E-09 | -2.1095E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.6 |  | 0.006 | printed | Fourth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.600; the light reaches the eye with -0.38
  diopters.
- The patent gives the conic P = 1 + K. Plane surfaces are printed with the radius 9999.
- The table was read by an AI from the text of the patent and traced before it was taken.
