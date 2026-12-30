# Tele extender behind the lens, 9 elements, 1.95 times

- lens: US8027097B2/example-1
- source: US8027097B2
- example: Numerical-Value Example 1, table 2, in text.md
- type: converter lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -124.47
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
| 1 | 45.838 | 1.6 | 1.88300 / 40.8 | element 1 |
| 2 | 23.277 | 1.8 | air |  |
| 3 | 35.275 | 7.21 | 1.60342 / 38.0 | element 2 |
| 4 | -47.454 | 2.61 | air |  |
| 5 | -56.981 | 1.2 | 1.77250 / 49.6 | element 3 |
| 6 | 44.889 | 8.2 | 1.69895 / 30.1 | element 4 |
| 7 | -19.036 | 1.2 | 1.88300 / 40.8 | element 5 |
| 8 | 58.668 | 4.77 | air |  |
| 9 | 57.612 | 5 | 1.61340 / 44.3 | element 6 |
| 10 | -120.184 | 2 | 1.84666 / 23.8 | element 7 |
| 11 | 111.953 | 5.21 | air |  |
| 12 | -155.434 | 6.09 | 1.61340 / 44.3 | element 8 |
| 13 | -25.349 | 0.2 | air |  |
| 14 | -87.97 | 1.55 | 1.84666 / 23.8 | element 9 |
| 15 | -457.285 | 58.72673 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -124.47 | mm | 0.498 | printed | lens table of Numerical-Value Example 1, table 2 in text.md |
| m | magnification |  | 1.95 |  | 0.01 | printed | Numerical-Value Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 7 is printed as 19.036. With it the focal length is +139.5 mm. With -19.036
  the printed -124.47 mm follows, and surface 7 is negative in the other three examples.
- The patent mounts it 20.56 mm behind the last surface of a 300 mm f/2.99 main lens. The place of
  the picture made by the main lens is not printed. The printed magnifications of all four
  attachments follow for the same place, 48.99 mm behind surface 1, so that is used as object
  distance. It is negative because the light runs towards a point behind the first surface.
- The sister patent US8223436B2 prints the same extender in table 7, with -19.036.
- The table was read by an AI from the text of the patent and traced before it was taken.
