# Eyepiece for a small display, 3 elements, 12.77 mm

- lens: US6958863B2/example-1
- source: US6958863B2
- example: Example 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.77
- half_field_deg: 11.005
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece by Olympus that shows a small display inside a camera to the eye. It has 3 elements and
1 aspheric surface. The focal length is 12.77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 6.59 from surface 1.
- Stop: 17 behind surface 5, as printed in the patent.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 5 mm for drawings.
- Half field: 11.005 degrees.
- Image plane: none, the light leaves for the eye. The last thickness is the printed distance to the
  pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.055 | 6.86 | 1.58913 / 61.14 | element 1 |
| 2 | -11.57 | 1.09 | air |  |
| 3 | 54.042 | 6.06 | 1.56384 / 60.67 | element 2 |
| 4 | -9.258 | 2.05 | 1.80518 / 25.42 | element 3 |
| 5 | -17.68 | 17 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.57513E-05 | 2.15451E-07 | -4.32763E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.77 | mm | 0.03831 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: the light from the display reaches the eye with -0.51 diopters (1/m; minus means that
  it seems to come from in front of the eye).
- The table was read by an AI from the text of the patent and traced before it was taken.
