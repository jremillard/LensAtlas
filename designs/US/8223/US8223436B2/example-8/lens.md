# Tele extender behind the lens, 9 elements, 2.03 times

- lens: US8223436B2/example-8
- source: US8223436B2
- example: Eighth Numerical Example, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -98.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
2.03 times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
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
| 1 | 56.341 | 1.6 | 1.77250 / 49.6 | element 1 |
| 2 | 26.3 | 2.39 | air |  |
| 3 | 59.137 | 4.91 | 1.62004 / 36.3 | element 2 |
| 4 | -53.658 | 3.15 | air |  |
| 5 | -66.605 | 1.2 | 1.81600 / 46.6 | element 3 |
| 6 | 69.186 | 2.24 | air |  |
| 7 | 36.88 | 8.2 | 1.59270 / 35.3 | element 4 |
| 8 | -23.182 | 1.2 | 1.81600 / 46.6 | element 5 |
| 9 | 73.242 | 3.26 | air |  |
| 10 | 85.639 | 5 | 1.48749 / 70.2 | element 6 |
| 11 | -905.768 | 2 | 2.34161 / 23.5 | element 7 |
| 12 | 307.862 | 5.3 | air |  |
| 13 | -133.122 | 6.09 | 1.51742 / 52.4 | element 8 |
| 14 | -26.459 | 0.2 | air |  |
| 15 | -86.749 | 1.55 | 1.80610 / 33.3 | element 9 |
| 16 | -503.198 | 58.80803 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -98.82 | mm | 0.395 | printed | lens table of Eighth Numerical Example in text.md |
| m | magnification |  | 2.03 |  | 0.007 | printed | Eighth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
