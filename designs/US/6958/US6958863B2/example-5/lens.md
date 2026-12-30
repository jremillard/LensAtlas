# Eyepiece for a small display, 2 elements, 18.24 mm

- lens: US6958863B2/example-5
- source: US6958863B2
- example: Example 5 in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 18.24
- half_field_deg: 7.725
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus that shows a small display inside a camera to the eye. It has 2 elements and
1 aspheric surface. The focal length is 18.24 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.91 from surface 1.
- Stop: 17 behind surface 4, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 5 mm for drawings.
- Half field: 7.725 degrees.
- Image plane: none, the light leaves for the eye. The last thickness is the printed distance to the
  pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.234 | 1.06 | 1.58423 / 30.49 | element 1 |
| 2 | 24.828 | 1.51 | air |  |
| 3 | 13.612 | 5.92 | 1.49236 / 57.86 | element 2 |
| 4 | -8.868 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 2.46412E-04 | 2.50349E-06 | 1.52473E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.24 | mm | 0.05472 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: the light from the display reaches the eye with -0.52 diopters (1/m; minus means that
  it seems to come from in front of the eye).
- The table was read by an AI from the text of the patent and traced before it was taken.
