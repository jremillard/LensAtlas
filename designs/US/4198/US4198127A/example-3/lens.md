# Zoom lens, 12 elements, 70 to 136 mm, f/4

- lens: US4198127A/example-3
- source: US4198127A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 136
- f_number: 4
- half_field_deg: 32.5 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system
having small distortion". It has 12 elements with spherical surfaces only. The focal length is 70 to
136 mm at f/4, with a half field of 32.5 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 4.53 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 70 | 4 | 32.5 | 59.81 | 7.07 | 76.60568 |
| 2 | 100 | 4 | not given | 23.57 | 3.65 | 102.4257 |
| 3 | 136 | 4 | 17.8 | 1.09 | 1.01 | 131.8904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 165.272 | 8 | 1.72916 / 54.7 | element 1 |
| 2 | -631.478 | 0.2 | air |  |
| 3 | -6022.471 | 3 | 1.834 / 37.2 | element 2 |
| 4 | 44.679 | 13.29 | air |  |
| 5 | -189.393 | 2.8 | 1.60311 / 60.7 | element 3 |
| 6 | 196.68 | 6.62 | air |  |
| 7 | 88.636 | 6.5 | 1.80518 / 25.4 | element 4 |
| 8 | 947.836 | d8 | air |  |
| 9 | 85.758 | 6 | 1.7725 / 49.6 | element 5 |
| 10 | -380.923 | 0.2 | air |  |
| 11 | 80.988 | 4.3 | 1.67 / 57.4 | element 6 |
| 12 | 136.517 | 0.2 | air |  |
| 13 | 60.031 | 4.2 | 1.6968 / 55.5 | element 7 |
| 14 | 113.839 | 8.03 | air |  |
| 15 | -182.989 | 12 | 1.80518 / 25.4 | element 8 |
| 16 | 44.92 | 6.4 | air |  |
| 17 | 189.55 | 5 | 1.67 / 57.4 | element 9 |
| 18 | -70.132 | d18 | air |  |
| 19 | 385.777 | 4.2 | 1.56732 / 42.8 | element 10 |
| 20 | -74.063 | 0.2 | air |  |
| 21 | -95.217 | 2 | 1.816 / 46.6 | element 11 |
| 22 | 60.356 | 1.2 | air |  |
| 23 | 76.829 | 4.5 | 1.804 / 46.6 | element 12 |
| 24 | -670.373 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the extra lens with primes. Here the surfaces are counted through, so the later
  numbers are two higher than in the patent.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
