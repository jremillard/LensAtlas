# Diffractive lens, 1 element, 3.75 mm, f/1.2

- lens: US6034819A/example-11
- source: US6034819A
- example: Example 11 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.2
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Diffractive optical element both
surfaces of which comprise diffractive surfaces". It has 1 elements and 2 aspheric surfaces. The
focal length is 3.75 mm at f/1.2, with a half field of 19.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6958 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 2 | infinity | 1.5 | 1.49241 / 57.66 | element 1 |
| 3 | infinity | 0 | 1001 / -3.45 | diffractive layer |
| 4 | -6958 | 3.21 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.4522E-06 | -2.2768E-07 | -1.1844E-07 |
| 4 | 0 | -1.1382E-05 | 2.0246E-07 | -2.0407E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.0112 | printed | Example 11 in text.md |
| bf | paraxial focus from the last surface |  | 3.21 | mm | 0.012 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive lens on both faces of one plastic lens. The patent describes each diffractive face as
  a layer without thickness and with the very high index 1001 (d line) or 1533 (900 nm): the small
  difference between the two radii gives the bending by the rings. The dispersion of the layer is
  that of diffraction (Abbe number -3.45).
- The table was read by an AI from the text of the patent and traced before it was taken.
