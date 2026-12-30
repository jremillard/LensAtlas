# Tele extender behind the lens, 9 elements, 1.93 times

- lens: US8027097B2/example-3
- source: US8027097B2
- example: Numerical-Value Example 3, table 4, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -122.5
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
| 1 | 49.83 | 1.6 | 1.88300 / 40.8 | element 1 |
| 2 | 23.185 | 1.85 | air |  |
| 3 | 35.557 | 7.05 | 1.65412 / 39.7 | element 2 |
| 4 | -46.498 | 1.92 | air |  |
| 5 | -59.005 | 1.2 | 1.77250 / 49.6 | element 3 |
| 6 | 43.373 | 8.2 | 1.69895 / 30.1 | element 4 |
| 7 | -19.332 | 1.2 | 1.88300 / 40.8 | element 5 |
| 8 | 67.563 | 8.01 | air |  |
| 9 | 71.755 | 5 | 1.62588 / 35.7 | element 6 |
| 10 | -67.36 | 2 | 1.84666 / 23.8 | element 7 |
| 11 | 132.602 | 2.14 | air |  |
| 12 | -164.863 | 6.09 | 1.65412 / 39.7 | element 8 |
| 13 | -25.521 | 0.2 | air |  |
| 14 | -71.715 | 1.55 | 1.84666 / 23.8 | element 9 |
| 15 | -403.337 | 59.39575 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -122.5 | mm | 0.49 | printed | lens table of Numerical-Value Example 3, table 4 in text.md |
| m | magnification |  | 1.93 |  | 0.01 | printed | Numerical-Value Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent mounts it 20.56 mm behind the last surface of a 300 mm f/2.99 main lens. The place of
  the picture made by the main lens is not printed. The printed magnifications of all four
  attachments follow for the same place, 48.99 mm behind surface 1, so that is used as object
  distance. It is negative because the light runs towards a point behind the first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
