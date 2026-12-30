# Zoom lens, 11 elements, 35.57 to 79.26 mm

- lens: US4781446A/numerical-example-4
- source: US4781446A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.57 to 79.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having a capability of introducing
special features into image formats". It has 11 elements with spherical surfaces only. The focal
length is 35.57 to 79.26 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d6 | d8 | d19 | d23 |
|---|---|---|---|---|---|
| 1 | 35.57 | 2.486 | 29.279 | 3.072 | 38.59 |
| 2 | 55.31 | 2.611 | 11.654 | 3.634 | 54.04 |
| 3 | 79.26 | 2.986 | 0.779 | 10.71 | 62.95 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.33 | 1.92 | 1.804 / 46.6 | element 1 |
| 2 | 22.51 | 6.15 | air |  |
| 3 | 357.45 | 3.35 | 1.63636 / 35.4 | element 2 |
| 4 | -70.03 | 2.43 | air |  |
| 5 | -61.72 | 1.4 | 1.804 / 46.6 | element 3 |
| 6 | 85.32 | d6 | air |  |
| 7 | 39.18 | 2.55 | 1.80518 / 25.4 | element 4 |
| 8 | 75.54 | d8 | air |  |
| 9 | 42.18 | 3 | 1.6968 / 55.5 | element 5 |
| 10 | -239.15 | 0.13 | air |  |
| 11 | 26.9 | 3.37 | 1.7725 / 49.6 | element 6 |
| 12 | 51.84 | 2.15 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 25.67 | 2.78 | 1.6516 / 58.6 | element 7 |
| 15 | 50.42 | 1.29 | air |  |
| 16 | 475.33 | 2.16 | 1.84666 / 23.9 | element 8 |
| 17 | 17.28 | 2.64 | air |  |
| 18 | 94.05 | 2.53 | 1.72342 / 38 | element 9 |
| 19 | -45.24 | d19 | air |  |
| 20 | -77.25 | 3.22 | 1.8061 / 40.9 | element 10 |
| 21 | 76.7 | 2.99 | air |  |
| 22 | 72.39 | 2.89 | 1.6668 / 33 | element 11 |
| 23 | -92.35 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.57 | mm | 0.142 | printed | Numerical Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.59 | mm | 0.5 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 55.31 | mm | 0.221 | printed | Numerical Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.04 | mm | 0.5 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 79.26 | mm | 0.317 | printed | Numerical Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 62.95 | mm | 0.5 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are 0.4 to 0.6 percent longer than printed and the image distances
  0.2 to 0.5 mm longer. The radii are printed with two decimals only; one of them may be slightly
  misprinted.
- For a soft-focus setting the patent moves the second group: d6 = 2.4863 and d8 = 2.0267 mm. It is
  not part of this file.
- The F-number is not printed for this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
