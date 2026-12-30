# Switching viewfinder with a picture inside, with the auxiliary lens in the light, 4 elements

- lens: US5321546A/configuration-2
- source: US5321546A
- example: Configuration 2 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Switching variable magnification finder".
It has 4 elements and 3 aspheric surfaces and shows the scene 0.40 times as large as the bare eye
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
- Half field: 28 degrees.
- Image plane: none, the light leaves the finder for the eye. The eye relief is not printed; the
  last thickness of 15 mm is only for drawings.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.5001 | 4 | 1.4923 / 57.71 | element 1 |
| 2 | -9.6764 | 1.7016 | air | asphere |
| 3 | 14.4842 | 9.8 | 1.4923 / 57.71 | element 2 |
| 4 | -5.4662 | 1.7998 | air | asphere |
| 5 | 21.5801 | 30.5161 | 1.4923 / 57.71 | element 3 |
| 6 | infinity | 0.2 | air |  |
| 7 | 17.6046 | 2.5 | 1.4923 / 57.71 | element 4, asphere |
| 8 | -27.3286 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.2556 | 2.6962E-04 | 2.5505E-06 | -4.9236E-08 | 7.3175E-10 |
| 4 | 0 | 2.8921E-03 | -2.9578E-06 | 0 | 0 |
| 7 | 0 | -5.5186E-05 | 1.7827E-07 | -1.0366E-08 | 1.0093E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_of_magnifications | angular magnification with the auxiliary lens divided by that without it, from the half fields 18.8 and 28 degrees |  | 0.6403 |  | 0.01 | printed | text.md, numerical data |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.403; the light reaches the eye with -0.74
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- No magnification is printed. The two printed half fields, 18.8 and 28 degrees, are seen under the
  same angle by the eye, so their tangents give the ratio of the two magnifications.
- The glass blocks are prisms that turn the picture upright, drawn straight. A field frame stands
  near surface 5.
- The lens of the other setting is in the folder [configuration-1](../configuration-1/lens.md).
- The table prints rR = 5.4662 and calls the lens positive; the sister patent US5321548A prints
  -5.4662 for the same lens. With the minus sign the light leaves with the same -0.74 diopters as
  without the auxiliary lens, so -5.4662 is used.
- The table prints d4 = 2000 for the space before the eyepiece; the other setting has 0.2000, which
  is used.
- The term F of surface 4 is -0.29578E-5 here and -0.39578E-5 in the sister patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
