# Relay lens, 13 elements, -81.05 mm

- lens: US12724339B2/example-2
- source: US12724339B2
- example: Example 2, in text.md
- type: relay lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -81.05
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Canon from a patent on attachment optical systems. It has 13 elements. The focal
length is -81.05 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -13.2 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.1071.
- Field: object heights up to 14.25.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.794 | 4 | 2.001 / 29.1 | element 1 |
| 2 | -16.842 | 0.3 | air |  |
| 3 | -16.247 | 1.2 | 1.53172 / 48.8 | element 2 |
| 4 | 90.12 | 5 | 2.001 / 29.1 | element 3 |
| 5 | -64.622 | 28.35 | air |  |
| 6 | 307.19 | 7.2 | 1.95375 / 32.3 | element 4 |
| 7 | -43.755 | 1.4 | 1.53172 / 48.8 | element 5 |
| 8 | 125.881 | 0.1 | air |  |
| 9 | 74.658 | 4.55 | 1.883 / 40.8 | element 6 |
| 10 | -195.909 | 23.15 | air |  |
| 11 | 51.767 | 3.2 | 1.883 / 40.8 | element 7 |
| 12 | 2684.644 | 0.1 | air |  |
| 13 | 16.068 | 4.2 | 1.95375 / 32.3 | element 8 |
| 14 | 39.361 | 1.05 | air |  |
| 15 | 79.949 | 0.8 | 1.80809 / 22.8 | element 9 |
| 16 | 8.457 | 2.7 | air |  |
| 17 | infinity | 7.25 | 1.51633 / 64.1 | prism, unfolded |
| 18 | infinity | 7.25 | 1.51633 / 64.1 | prism, unfolded |
| 19 | infinity | 1.55 | air |  |
| 20 | -11.043 | 1 | 1.6843 / 26.8 | element 10 |
| 21 | -70.466 | 0.23 | air |  |
| 22 | -30.444 | 4 | 1.883 / 40.8 | element 11 |
| 23 | -14.396 | 0.1 | air |  |
| 24 | 162.431 | 2.95 | 1.497 / 81.5 | element 12 |
| 25 | -17.422 | 0.1 | air |  |
| 26 | 27.834 | 3.25 | 1.59522 / 67.7 | element 13 |
| 27 | 646.299 | 0.1 | air |  |
| 28 | infinity | 8.4 | 1.51633 / 64.1 | prism, unfolded |
| 29 | infinity | 8.4 | 1.51633 / 64.1 | prism, unfolded |
| 30 | infinity | 17.33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -81.05 | mm | -0.3222 | printed | lens table of Example 2 in text.md |
| m | magnification of the picture of the imaging lens |  | -0.6 |  |  | printed | lens table of Example 2 in text.md |
| bf | paraxial image from the last surface of the table |  | 17.33 | mm | 0.1 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The imaging lens in front, 50 mm long in focus, is not given. The table prints its place, 36.8 mm
  in front of surface 1. A thin lens there makes its picture 13.2 mm behind surface 1. That picture
  is the object here, so its distance is negative.
- The table was read by an AI from the text of the patent and traced before it was taken.
