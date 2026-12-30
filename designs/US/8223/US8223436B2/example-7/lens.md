# Tele extender behind the lens, 9 elements, 2 times

- lens: US8223436B2/example-7
- source: US8223436B2
- example: Seventh Numerical Example, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -92.31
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
| 1 | 113.281 | 1.2 | 1.83481 / 42.7 | element 1 |
| 2 | 20.092 | 7.8 | 1.60342 / 38.0 | element 2 |
| 3 | -61.246 | 4.83 | air |  |
| 4 | -108.597 | 1.2 | 1.78800 / 47.4 | element 3 |
| 5 | 17.169 | 11.2 | 1.65412 / 39.7 | element 4 |
| 6 | -20.317 | 1.2 | 1.77250 / 49.6 | element 5 |
| 7 | 68.558 | 1.03 | air |  |
| 8 | 45.271 | 4.4 | 1.69895 / 30.1 | element 6 |
| 9 | -171.695 | 1.74 | air |  |
| 10 | -42.269 | 1.2 | 1.92286 / 18.9 | element 7 |
| 11 | 1788.303 | 3 | air |  |
| 12 | -256.49 | 6.42 | 1.65412 / 39.7 | element 8 |
| 13 | -25.133 | 0.16 | air |  |
| 14 | -72.143 | 1.5 | 1.77250 / 49.6 | element 9 |
| 15 | -489.016 | 57.69051 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -92.31 | mm | 0.369 | printed | lens table of Seventh Numerical Example in text.md |
| m | magnification |  | 2 |  | 0.007 | printed | Seventh Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
