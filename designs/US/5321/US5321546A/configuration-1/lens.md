# Switching viewfinder with a picture inside, without the auxiliary lens, 3 elements

- lens: US5321546A/configuration-1
- source: US5321546A
- example: Configuration 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 18.8
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Switching variable magnification finder".
It has 3 elements and 2 aspheric surfaces and shows the scene 0.63 times as large as the bare eye
sees it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 4 mm for drawings.
- Half field: 18.8 degrees.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5001 | 4 | 1.4923 / 57.71 | element 1 |
| 2 | -9.6764 | 13.3014 | air | asphere |
| 3 | 21.5801 | 30.5161 | 1.4923 / 57.71 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.6046 | 2.5 | 1.4923 / 57.71 | element 3, asphere |
| 6 | -27.3286 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.2556 | 2.6962E-04 | 2.5505E-06 | -4.9236E-08 | 7.3175E-10 |
| 5 | 0 | -5.5186E-05 | 1.7827E-07 | -1.0366E-08 | 1.0093E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_of_magnifications | angular magnification with the auxiliary lens divided by that without it, from the half fields 18.8 and 28 degrees |  | 0.6403 |  | 0.01 | printed | text.md, numerical data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.631; the light reaches the eye with -0.74
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- No magnification is printed. The two printed half fields, 18.8 and 28 degrees, are seen under the
  same angle by the eye, so their tangents give the ratio of the two magnifications.
- The glass blocks are prisms that turn the picture upright, drawn straight. A field frame stands
  near surface 3.
- The lens of the other setting is in the folder [configuration-2](../configuration-2/lens.md).
- The table was read by an AI from the text of the patent and traced before it was taken.
