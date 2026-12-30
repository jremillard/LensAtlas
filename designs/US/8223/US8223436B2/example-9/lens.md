# Tele extender behind the lens, 9 elements, 2 times

- lens: US8223436B2/example-9
- source: US8223436B2
- example: Ninth Numerical Example, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -111.16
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

- Object at a distance of -48.99 from surface 1.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.23 | 1.4 | 1.80400 / 46.6 | element 1 |
| 2 | 22.39 | 9 | 1.65412 / 39.7 | element 2 |
| 3 | -64.196 | 4.71 | air |  |
| 4 | -135.099 | 1.4 | 1.77250 / 49.6 | element 3 |
| 5 | 17.415 | 10.32 | 1.65412 / 39.7 | element 4 |
| 6 | -29.652 | 1.2 | 1.88300 / 40.8 | element 5 |
| 7 | 59.366 | 1.05 | air |  |
| 8 | 37.888 | 9.97 | 1.61340 / 44.3 | element 6 |
| 9 | -22.701 | 1.4 | 1.80610 / 33.3 | element 7 |
| 10 | -302.164 | 4.67 | air |  |
| 11 | -32.442 | 1.7 | 1.59282 / 68.6 | element 8 |
| 12 | 61.808 | 11.21 | 1.51633 / 64.1 | element 9 |
| 13 | -24.998 | 48.78103 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -111.16 | mm | 0.445 | printed | lens table of Ninth Numerical Example in text.md |
| m | magnification |  | 2 |  | 0.007 | printed | Ninth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
