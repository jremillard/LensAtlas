# Tele extender behind the lens, 7 elements, 1.8 times

- lens: US8223436B2/example-12
- source: US8223436B2
- example: Twelfth Numerical Example, in text.md
- type: converter lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -251.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
1.8 times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 7 elements.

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
| 1 | 162.141 | 1.4 | 1.79952 / 42.2 | element 1 |
| 2 | 16.392 | 7.15 | 1.65412 / 39.7 | element 2 |
| 3 | -34.8 | 3.1 | air |  |
| 4 | -30.8 | 1.4 | 1.77250 / 49.6 | element 3 |
| 5 | 22.251 | 8.31 | 1.59551 / 39.2 | element 4 |
| 6 | -124.994 | 12.85 | air |  |
| 7 | -30.461 | 6 | 1.61340 / 44.3 | element 5 |
| 8 | -21.593 | 1.55 | air |  |
| 9 | -31.121 | 1.7 | 1.80518 / 25.4 | element 6 |
| 10 | 65.61 | 10.51 | 1.69895 / 30.1 | element 7 |
| 11 | -35.913 | 52.7099 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -251.89 | mm | 1.01 | printed | lens table of Twelfth Numerical Example in text.md |
| m | magnification |  | 1.8 |  | 0.007 | printed | Twelfth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
