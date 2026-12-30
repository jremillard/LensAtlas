# Eyepiece for a small display, 2 elements, 21.21 mm

- lens: US6958863B2/example-6
- source: US6958863B2
- example: Example 6 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 21.21
- half_field_deg: 15.02
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus that shows a small display inside a camera to the eye. It has 2 elements and
1 aspheric surface. The focal length is 21.21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 14.64 from surface 1.
- Stop: 17 behind surface 4, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 5 mm for drawings.
- Half field: 15.02 degrees.
- Image plane: none, the light leaves for the eye. The last thickness is the printed distance to the
  pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -37.022 | 1.02 | 1.58423 / 30.49 | element 1 |
| 2 | 52.882 | 1.32 | air |  |
| 3 | 15.833 | 6.82 | 1.52542 / 55.78 | element 2, asphere |
| 4 | -13.482 | 17 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.24211E-04 | 6.9237E-07 | -1.96757E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21.21 | mm | 0.06363 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: the light from the display reaches the eye with -0.48 diopters (1/m; minus means that
  it seems to come from in front of the eye).
- The table was read by an AI from the text of the patent and traced before it was taken.
