# Tele extender behind the lens, 9 elements, 1.94 times

- lens: US8027097B2/example-2
- source: US8027097B2
- example: Numerical-Value Example 2, table 3, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -122.07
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
| 1 | 45.93 | 1.6 | 1.88300 / 40.8 | element 1 |
| 2 | 23.101 | 1.89 | air |  |
| 3 | 35.791 | 7.75 | 1.60342 / 38.0 | element 2 |
| 4 | -46.003 | 2.3 | air |  |
| 5 | -57.853 | 1.2 | 1.77250 / 49.6 | element 3 |
| 6 | 44.676 | 8.2 | 1.69895 / 30.1 | element 4 |
| 7 | -18.887 | 1.2 | 1.88300 / 40.8 | element 5 |
| 8 | 64.81 | 6.05 | air |  |
| 9 | 59.425 | 5 | 1.65412 / 39.7 | element 6 |
| 10 | -86.355 | 2 | 1.84666 / 23.8 | element 7 |
| 11 | 95.171 | 3.62 | air |  |
| 12 | -205.306 | 6.09 | 1.65412 / 39.7 | element 8 |
| 13 | -25.723 | 0.2 | air |  |
| 14 | -77.301 | 1.55 | 1.84666 / 23.8 | element 9 |
| 15 | -553.877 | 58.75834 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -122.07 | mm | 0.488 | printed | lens table of Numerical-Value Example 2, table 3 in text.md |
| m | magnification |  | 1.94 |  | 0.01 | printed | Numerical-Value Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent mounts it 20.56 mm behind the last surface of a 300 mm f/2.99 main lens. The place of
  the picture made by the main lens is not printed. The printed magnifications of all four
  attachments follow for the same place, 48.99 mm behind surface 1, so that is used as object
  distance. It is negative because the light runs towards a point behind the first surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
