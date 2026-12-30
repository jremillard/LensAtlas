# Projection lens with a long working distance, 9 elements, 27.19 mm, 50 times

- lens: US4426136A/example-2
- source: US4426136A
- example: Example 2 in text.md
- type: projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 27.19
- magnification: 0.02
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Nippon Kogaku K.K. from the patent "Projection lens with long working
distance". It has 9 elements with spherical surfaces only. The focal length is 27.19 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1322 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 11.148.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.7 | 4 | 1.7847 / 26.1 | element 1 |
| 2 | -354.95 | 0.2 | air |  |
| 3 | 217.809 | 2.5 | 1.717 / 47.9 | element 2 |
| 4 | 22.36 | 14.7 | air |  |
| 5 | 42.07 | 3 | 1.6779 / 55.5 | element 3 |
| 6 | 21.047 | 65.1 | air |  |
| 7 | -130.413 | 6.3 | 1.62041 / 60.3 | element 4 |
| 8 | -42.4 | 10 | air |  |
| 9 | -173.84 | 4 | 1.744 / 44.9 | element 5 |
| 10 | 50.25 | 10 | 1.50032 / 81.9 | element 6 |
| 11 | -67.38 | 3 | air |  |
| 12 | 311.42 | 7.5 | 1.50032 / 81.9 | element 7 |
| 13 | -40.393 | 2.4 | 1.744 / 44.9 | element 8 |
| 14 | -242.51 | 0.8 | air |  |
| 15 | 74.129 | 5.2 | 1.62041 / 60.3 | element 9 |
| 16 | -123.061 | 82.96 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 27.19 | mm | 0.109 | printed | Example 2 in text.md |
| f1 | focal length of surfaces 1 to 4 |  | -102.61 | mm | 0.03 | printed | Example 2 in text.md |
| f2 | focal length of surfaces 5 to 6 |  | -65.93 | mm | 0.02 | printed | Example 2 in text.md |
| image_distance | distance from the last surface to the image |  | 82.96 | mm | 0.4 | printed | Example 2 in text.md |
| magnification | magnification, absolute value |  | 0.02 |  | 0.0003 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the working distance 82.96 mm; the table gives 83.27 mm for the printed screen
  distance of 1322 mm. The printed total length, 1543.7 mm, is the sum of all distances.
- The numerical aperture, 0.205, is printed for the side of the projected object, behind the last
  surface. The table runs from the screen to the object, so the printed magnification 50 is 1/50
  here.
- The two printed focal lengths of the first groups follow to all digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
