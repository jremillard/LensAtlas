# Viewfinder with a mask in the prism, 0.5 times

- lens: US5521761A/embodiment-6
- source: US5521761A
- example: Sixth embodiment, in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28.65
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
- Half field: 28.65 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the eye relief,
  and the last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.7514 | 2 | 1.68893/31.08 |  |
| 2 | -5.5379 | 0.2 | air |  |
| 3 | 24.7699 | 6 | 1.69350/53.23 |  |
| 4 | -9.6569 | 0.2 | air | asphere |
| 5 | 162.6302 | 1.62 | 1.67790/55.33 |  |
| 6 | -92.3987 | 0.4 | air |  |
| 7 | infinity | 17.5 | 1.67790/55.33 |  |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 1 | air |  |
| 10 | infinity | 28.1 | 1.72916/54.68 |  |
| 11 | -37.5586 | 2 | air |  |
| 12 | 41.2531 | 3.5 | 1.67790/55.33 | asphere |
| 13 | -37.44 | 16.314 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -1.1817 | 3.614E-05 | 1.5916E-06 | -2.3852E-08 | 1.5612E-10 |
| 12 | 0 | -6.9205E-06 | 2.4822E-09 | 3.104E-09 | -4.1156E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification | angular magnification | paraxial | 0.5 |  | 0.006 | printed | Sixth embodiment, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.500; the light reaches the eye with -0.42
  diopters.
- The patent gives the conic P = 1 + K. Plane surfaces are printed with the radius 9999.
- The table was read by an AI from the text of the patent and traced before it was taken.
