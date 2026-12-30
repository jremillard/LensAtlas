# Viewfinder with a picture inside and a rotating prism, wide setting, 3 elements

- lens: US5321548A/embodiment-1-setting-1
- source: US5321548A
- example: Embodiment 1, setting 1 in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: AI

## Description

A viewfinder by Olympus Optical Co., Ltd. from the patent "Real image mode variable magnification
finder optical system". It has 3 elements and 2 aspheric surfaces and shows the scene 0.40 times as
large as the bare eye sees it.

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
| 1 | 8.91 | 9.742 | 1.4923 / 57.71 | element 1 |
| 2 | -5.3804 | 6.0906 | air | asphere |
| 3 | 21.5801 | 30.5161 | 1.4923 / 57.71 | element 2 |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.6046 | 2.5 | 1.4923 / 57.71 | element 3, asphere |
| 6 | -27.3286 | 15 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.55E-03 | 6.1962E-05 | -3.6763E-06 | 1.2025E-07 |
| 5 | 0 | -5.5186E-05 | 1.7827E-07 | -1.0366E-08 | 1.0093E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_of_magnifications | angular magnification of the wide setting divided by that of the tele setting, from the half fields 28 and 15.2 degrees |  | 0.511 |  | 0.025 | printed | text.md, first embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated for an object at infinity: magnification 0.403; the light reaches the eye with -0.74
  diopters. The picture is upside down in the calculation (minus sign); the prism of the real finder
  turns it upright.
- No magnification is printed. The two printed half fields, 28 and 15.2 degrees, are seen under the
  same angle by the eye, so their tangents give the ratio of the two magnifications. The tables give
  0.532, the half fields 0.511.
- The glass blocks are prisms that turn the picture upright, drawn straight. A field frame stands
  near surface 3.
- The lens of the other setting is in the folder
  [embodiment-1-setting-2](../embodiment-1-setting-2/lens.md).
- In the wide setting the first lens is a prism with curved faces; it is replaced by a lens in the
  tele setting.
- The table prints r5 = 17.6406. All other tables of the patent print 17.6046 for the same eyepiece,
  and only with it both settings leave the finder with -0.74 diopters; 17.6046 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
