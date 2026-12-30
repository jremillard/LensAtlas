# Tele extender behind the lens, 9 elements, 2 times

- lens: US8223436B2/example-1
- source: US8223436B2
- example: First Numerical Example, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length 2
times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 9 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -49 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.911 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 19.084 | 7.8 | 1.59551 / 39.2 | element 2 |
| 3 | -62.129 | 4.42 | air |  |
| 4 | -94.475 | 1.2 | 1.77250 / 49.6 | element 3 |
| 5 | 16.798 | 11.2 | 1.65412 / 39.7 | element 4 |
| 6 | -21.079 | 1.2 | 1.77250 / 49.6 | element 5 |
| 7 | 56.504 | 2.18 | air |  |
| 8 | 48.089 | 4.36 | 1.69895 / 30.1 | element 6 |
| 9 | -123.608 | 1.7 | air |  |
| 10 | -39.122 | 1.2 | 1.92286 / 18.9 | element 7 |
| 11 | -1369.218 | 2.29 | air |  |
| 12 | -187.967 | 6.57 | 1.65412 / 39.7 | element 8 |
| 13 | -24.27 | 0.15 | air |  |
| 14 | -85.052 | 1.5 | 1.77250 / 49.6 | element 9 |
| 15 | -1401.904 | 57.31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | 2 |  | 0.007 | printed | First Numerical Example in text.md |
| bf | paraxial image from the last surface of the table |  | 57.31 | mm | 0.05 | printed | First Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. The front face stands 10.35 mm behind the last surface of the
  main lens of table 1 (back focus 59.35 mm; LensAtlas has it as US6115188A/example-1), so that
  point is 49.0 mm behind it. Surface 1 of the patent is only a plane in the air at the last surface
  of the main lens and is left out, so all numbers are one smaller here.
- The patent prints the focal length of the main lens and extender together, 586.01 mm, not that of
  the extender alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
