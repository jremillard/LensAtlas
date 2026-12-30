# Diffractive lens, 1 element, 35.08 mm, f/10

- lens: US6034819A/example-3
- source: US6034819A
- example: Example 3 in text.md
- type: camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.08
- f_number: 10
- half_field_deg: 31.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Diffractive optical element both
surfaces of which comprise diffractive surfaces". It has 1 elements and 2 aspheric surfaces. The
focal length is 35.08 mm at f/10, with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.06231 | 0 | 1001 / -3.45 | diffractive layer, asphere |
| 2 | 6.06249 | 2.8 | 1.49241 / 57.66 | element 1 |
| 3 | 7.36331 | 0 | 1001 / -3.45 | diffractive layer |
| 4 | 7.36321 | 2 | air | asphere |
| 5 | infinity | 27.41 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.5812E-08 | 2.8355E-08 | -2.0264E-09 | 7.9702E-11 |
| 4 | 0 | 1.9277E-07 | 5.9853E-08 | -4.173E-09 | 2.5641E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.08 | mm | 0.1052 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 27.41 | mm | 0.012 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Diffractive lens on both faces of one plastic lens. The patent describes each diffractive face as
  a layer without thickness and with the very high index 1001 (d line) or 1533 (900 nm): the small
  difference between the two radii gives the bending by the rings. The dispersion of the layer is
  that of diffraction (Abbe number -3.45).
- The table was read by an AI from the text of the patent and traced before it was taken.
