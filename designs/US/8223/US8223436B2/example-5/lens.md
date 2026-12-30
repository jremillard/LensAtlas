# Tele extender behind the lens, 11 elements, 1.98 times

- lens: US8223436B2/example-5
- source: US8223436B2
- example: Fifth Numerical Example, in text.md
- type: converter lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -110.37
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
1.98 times as long. From the patent "Rear attachment lens, imaging optical system and image pickup
apparatus". It has 11 elements.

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
| 1 | 74.075 | 1.6 | 1.88300 / 40.8 | element 1 |
| 2 | 25.274 | 2.62 | air |  |
| 3 | 34.423 | 5.2 | 1.62588 / 35.7 | element 2 |
| 4 | -66.863 | 1.5 | 1.71300 / 53.9 | element 3 |
| 5 | -99.511 | 7.29 | air |  |
| 6 | -1362.683 | 1.2 | 1.72916 / 54.7 | element 4 |
| 7 | 19.314 | 7 | 1.64769 / 33.8 | element 5 |
| 8 | -30.435 | 0.52 | air |  |
| 9 | -32 | 1.2 | 1.88300 / 40.8 | element 6 |
| 10 | 49.412 | 2.62 | air |  |
| 11 | 40.183 | 4.6 | 1.61340 / 44.3 | element 7 |
| 12 | -52.456 | 2 | 1.94595 / 18.0 | element 8 |
| 13 | -626.881 | 4.16 | air |  |
| 14 | -43.713 | 1.5 | 1.83481 / 42.7 | element 9 |
| 15 | 74.821 | 8.46 | 1.65412 / 39.7 | element 10 |
| 16 | -24.999 | 0.95 | air |  |
| 17 | -71.68 | 1.55 | 1.84666 / 23.8 | element 11 |
| 18 | -104.939 | 52.91695 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -110.37 | mm | 0.441 | printed | lens table of Fifth Numerical Example in text.md |
| m | magnification |  | 1.98 |  | 0.007 | printed | Fifth Numerical Example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is negative because the light runs towards a point behind the first surface:
  the picture made by the main lens. Its place, 48.99 mm behind surface 1, is the one that fits all
  extenders of this group. The main lens for them is US8027097B2/main-lens. It stands 20.56 mm in
  front.
- The table was read by an AI from the text of the patent and traced before it was taken.
