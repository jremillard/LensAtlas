# Viewfinder with a mask in the prism, 0.7 times

- lens: US5521761A/embodiment-3
- source: US5521761A
- example: Third embodiment, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 27.2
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
- Half field: 27.2 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.7501 | 4.529 | 1.61484/51.17 |  |
| 2 | -18.9323 | 0.796 | air | asphere |
| 3 | 46.4176 | 5.499 | 1.74950/35.27 |  |
| 4 | -10.271 | 0.2 | air | asphere |
| 5 | 61.1569 | 38 | 1.86300/41.53 |  |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 1 | air |  |
| 8 | infinity | 17.044 | 1.50137/56.40 |  |
| 9 | infinity | 4.496 | air |  |
| 10 | 25.2411 | 3.5 | 1.74950/35.27 | asphere |
| 11 | -27.2592 | 15.971 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0381 | 1.6776E-04 | 3.7005E-06 | 1.1511E-07 | -2.8415E-10 |
| 4 | -0.7813 | -2.462E-05 | -1.1955E-07 | -8.764E-10 | 9.3672E-11 |
| 10 | 0 | -3.2264E-05 | -1.5248E-08 | 7.193E-10 | -1.0399E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.7 |  | 0.006 | printed | Third embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.700; the light reaches the eye with -0.34
  diopters.
- The patent gives the conic P = 1 + K. Plane surfaces are printed with the radius 9999.
- The table was read by an AI from the text of the patent and traced before it was taken.
