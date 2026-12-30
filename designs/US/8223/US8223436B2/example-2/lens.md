# Tele extender behind the lens, 9 elements, 2 times

- lens: US8223436B2/example-2
- source: US8223436B2
- example: Second Numerical Example, in text.md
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
| 1 | 136.414 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 22.175 | 7.36 | 1.59551 / 39.2 | element 2 |
| 3 | -68.331 | 9.43 | air |  |
| 4 | -58.764 | 1.2 | 1.77250 / 49.6 | element 3 |
| 5 | 18.051 | 11.19 | 1.62588 / 35.7 | element 4 |
| 6 | -20.915 | 1.2 | 1.77250 / 49.6 | element 5 |
| 7 | 71.344 | 0.58 | air |  |
| 8 | 51.044 | 7.75 | 1.74950 / 35.3 | element 6 |
| 9 | -27.171 | 1.2 | 1.80810 / 22.8 | element 7 |
| 10 | 90.127 | 1.42 | air |  |
| 11 | 150.04 | 8.06 | 1.65412 / 39.7 | element 8 |
| 12 | -27.823 | 0.15 | air |  |
| 13 | -71.798 | 1.5 | 1.77250 / 49.6 | element 9 |
| 14 | 1016.662 | 52.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | 2 |  | 0.007 | printed | Second Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 52.75 | mm | 0.05 | printed | Second Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. The front face stands 10.35 mm behind the last surface of the
  main lens of table 1 (back focus 59.35 mm; LensAtlas has it as US6115188A/example-1), so that
  point is 49.0 mm behind it. Surface 1 of the patent is only a plane in the air at the last surface
  of the main lens and is left out, so all numbers are one smaller here.
- The patent prints the focal length of the main lens and extender together, 586.02 mm, not that of
  the extender alone.
- The table was read by an AI from the text of the patent and traced before it was taken.
