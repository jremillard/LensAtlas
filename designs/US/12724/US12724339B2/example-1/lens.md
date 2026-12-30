# Relay lens, 11 elements, -95.59 mm

- lens: US12724339B2/example-1
- source: US12724339B2
- example: Example 1, in text.md
- type: relay lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -95.59
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from a patent on attachment optical systems. It has 11 elements. The focal
length is -95.59 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -4.48 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1071.
- Field: object heights up to 14.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.234 | 1.2 | 1.51633 / 64.1 | element 1 |
| 2 | 126.496 | 6.42 | 2.00069 / 25.5 | element 2 |
| 3 | -39.493 | 5.17 | air |  |
| 4 | 59.487 | 7.41 | 1.963 / 24.1 | element 3 |
| 5 | -44.1 | 1.4 | 1.51823 / 58.9 | element 4 |
| 6 | 32.163 | 18.47 | air |  |
| 7 | infinity | 15.1 | air |  |
| 8 | 30.953 | 5.38 | 1.883 / 40.8 | element 5 |
| 9 | -92.127 | 0.1 | air |  |
| 10 | 16.091 | 4.15 | 1.883 / 40.8 | element 6 |
| 11 | 43.5 | 0.69 | air |  |
| 12 | 1356.279 | 0.8 | 1.7783 / 23.9 | element 7 |
| 13 | 9.045 | 2.75 | air |  |
| 14 | infinity | 6.7 | 1.51633 / 64.1 | prism, unfolded |
| 15 | infinity | 6.7 | 1.51633 / 64.1 | prism, unfolded |
| 16 | infinity | 1.66 | air |  |
| 17 | -9.937 | 1 | 1.6398 / 34.5 | element 8 |
| 18 | 147.01 | 0.75 | air |  |
| 19 | -27.958 | 3.05 | 1.883 / 40.8 | element 9 |
| 20 | -14.467 | 0.1 | air |  |
| 21 | 76.301 | 3.58 | 1.497 / 81.5 | element 10 |
| 22 | -14.31 | 0.1 | air |  |
| 23 | 28.42 | 3.4 | 1.497 / 81.5 | element 11 |
| 24 | -353.815 | 30.02 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -95.59 | mm | -0.3804 | printed | lens table of Example 1 in text.md |
| m | magnification of the picture of the imaging lens |  | -0.6 |  |  | printed | lens table of Example 1 in text.md |
| bf | paraxial image from the last surface of the table |  | 30.02 | mm | 0.1 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The imaging lens in front, 50 mm long in focus, is not given. The table prints its place, 45.52 mm
  in front of surface 1. A thin lens there makes its picture 4.48 mm behind surface 1. That picture
  is the object here, so its distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
