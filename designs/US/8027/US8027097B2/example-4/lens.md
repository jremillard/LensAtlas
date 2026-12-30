# Tele extender behind the lens, 9 elements, 1.99 times

- lens: US8027097B2/example-4
- source: US8027097B2
- example: Numerical-Value Example 4, table 5, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -104.29
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An extender by Canon that goes between a telephoto lens and the camera and makes the focal length
about twice as long. From the patent "Rear attachment lens and image-forming optical system using
the same". It has 9 elements.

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
| 1 | 55.412 | 1.6 | 1.88300 / 40.8 | element 1 |
| 2 | 23.948 | 3.49 | air |  |
| 3 | 34.863 | 6.24 | 1.68893 / 31.1 | element 2 |
| 4 | -54.897 | 2.31 | air |  |
| 5 | -77.503 | 1.2 | 1.77250 / 49.6 | element 3 |
| 6 | 41.658 | 8.2 | 1.63980 / 34.5 | element 4 |
| 7 | -21.36 | 1.2 | 1.88300 / 40.8 | element 5 |
| 8 | 96.03 | 2.41 | air |  |
| 9 | 68.813 | 5 | 1.57501 / 41.5 | element 6 |
| 10 | -144.939 | 2 | 2.14352 / 17.8 | element 7 |
| 11 | 104.012 | 6.02 | air |  |
| 12 | -582.119 | 6.09 | 1.74950 / 35.3 | element 8 |
| 13 | -27.173 | 0.2 | air |  |
| 14 | -59.428 | 1.55 | 1.83400 / 37.2 | element 9 |
| 15 | -738.311 | 59.84777 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -104.29 | mm | 0.417 | printed | lens table of Numerical-Value Example 4, table 5 in text.md |
| m | magnification |  | 1.99 |  | 0.01 | printed | Numerical-Value Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent mounts it 20.56 mm behind the last surface of a 300 mm f/2.99 main lens. The place of
  the picture made by the main lens is not printed. The printed magnifications of all four
  attachments follow for the same place, 48.99 mm behind surface 1, so that is used as object
  distance. It is negative because the light runs towards a point behind the first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
