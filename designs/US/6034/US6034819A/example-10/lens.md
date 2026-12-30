# Diffractive lens, 1 element, 3.75 mm, f/1.1

- lens: US6034819A/example-10
- source: US6034819A
- example: Example 10 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 1.1
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Diffractive optical element both
surfaces of which comprise diffractive surfaces". It has 1 elements and 2 aspheric surfaces. The
focal length is 3.75 mm at f/1.1, with a half field of 19 degrees.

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
- Half field: 19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.91481 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 2 | 2.9154 | 3.8 | 1.49241 / 57.66 | element 1 |
| 3 | -2.92907 | 0 | 1001 / -3.45 | diffractive layer |
| 4 | -2.92989 | 1.47 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.5307E-06 | 2.7369E-06 | -1.291E-06 | 2.0098E-07 |
| 4 | 0 | -2.0982E-05 | 5.0215E-05 | -2.2606E-05 | 3.2339E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.0112 | printed | Example 10 in text.md |
| bf | paraxial focus from the last surface |  | 1.47 | mm | 0.012 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive lens on both faces of one plastic lens. The patent describes each diffractive face as
  a layer without thickness and with the very high index 1001 (d line) or 1533 (900 nm): the small
  difference between the two radii gives the bending by the rings. The dispersion of the layer is
  that of diffraction (Abbe number -3.45).
- Radius 2 is printed as 2.9150, one digit short of the others. It is taken as 2.91540: only so do
  the focal length (3.75) and the back focal length (1.47) follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
