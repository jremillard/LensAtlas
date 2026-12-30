# Tele extender behind the lens, 10 elements, 1.98 times

- lens: US8223436B2/example-6
- source: US8223436B2
- example: Sixth Numerical Example, in text.md
- type: converter lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -94.83
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
1.98 times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 10 elements.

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
| 1 | 87.692 | 1.5 | 1.88300 / 40.8 | element 1 |
| 2 | 25.847 | 1.15 | air |  |
| 3 | 35.435 | 4.5 | 1.59270 / 35.3 | element 2 |
| 4 | -76.222 | 2.75 | air |  |
| 5 | 4295.09 | 2.8 | 1.84666 / 23.8 | element 3 |
| 6 | -158.452 | 1.5 | 1.88300 / 40.8 | element 4 |
| 7 | 19.452 | 5.15 | 1.72825 / 28.5 | element 5 |
| 8 | 254.19 | 5 | air |  |
| 9 | -48.885 | 1.7 | 1.84666 / 23.8 | element 6 |
| 10 | -80.793 | 4.46 | air |  |
| 11 | 89.139 | 6.26 | 1.65412 / 39.7 | element 7 |
| 12 | -30.677 | 1.5 | 1.84666 / 23.8 | element 8 |
| 13 | 5687.213 | 1.9 | air |  |
| 14 | -123.647 | 5.68 | 1.69895 / 30.1 | element 9 |
| 15 | -28.615 | 0.15 | air |  |
| 16 | -118.232 | 1.8 | 1.88300 / 40.8 | element 10 |
| 17 | 119.193 | 58.60689 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -94.83 | mm | 0.379 | printed | lens table of Sixth Numerical Example in text.md |
| m | magnification |  | 1.98 |  | 0.007 | printed | Sixth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
