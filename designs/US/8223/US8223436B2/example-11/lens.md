# Tele extender behind the lens, 8 elements, 1.99 times

- lens: US8223436B2/example-11
- source: US8223436B2
- example: Eleventh Numerical Example, in text.md
- type: converter lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -164.23
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
1.99 times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 8 elements.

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
| 1 | -447.15 | 1.4 | 1.80400 / 46.6 | element 1 |
| 2 | 21.727 | 4.96 | 1.65412 / 39.7 | element 2 |
| 3 | -59.037 | 11.04 | air |  |
| 4 | -52.994 | 1.4 | 1.77250 / 49.6 | element 3 |
| 5 | 33.866 | 9 | 1.65412 / 39.7 | element 4 |
| 6 | -24.854 | 1.5 | air |  |
| 7 | -23.556 | 1.2 | 1.80610 / 33.3 | element 5 |
| 8 | 32.813 | 6.57 | 1.69895 / 30.1 | element 6 |
| 9 | -117.562 | 11.97 | air |  |
| 10 | -42.972 | 1.7 | 1.84666 / 23.8 | element 7 |
| 11 | -107.865 | 7.93 | 1.65412 / 39.7 | element 8 |
| 12 | -28.173 | 48.75781 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -164.23 | mm | 0.657 | printed | lens table of Eleventh Numerical Example in text.md |
| m | magnification |  | 1.99 |  | 0.007 | printed | Eleventh Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
