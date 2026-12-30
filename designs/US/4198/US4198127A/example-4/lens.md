# Zoom lens, 12 elements, 70 to 136 mm, f/4

- lens: US4198127A/example-4
- source: US4198127A
- example: Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70 to 136
- f_number: 4
- half_field_deg: 32.6 to 17.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system
having small distortion". It has 12 elements with spherical surfaces only. The focal length is 70 to
136 mm at f/4, with a half field of 32.6 to 17.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3.78 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d18 | d24 |
|---|---|---|---|---|---|---|
| 1 | 70 | 4 | 32.6 | 65.46 | 2.04 | 79.61306 |
| 2 | 100 | 4 | not given | 25.65 | 2.04 | 100.0404 |
| 3 | 136 | 4 | 17.8 | 1.06 | 2.04 | 124.5561 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.551 | 8 | 1.72916 / 54.7 | element 1 |
| 2 | -919.436 | 0.2 | air |  |
| 3 | 1170.419 | 3 | 1.834 / 37.2 | element 2 |
| 4 | 45.376 | 13.29 | air |  |
| 5 | -213.975 | 2.8 | 1.60311 / 60.7 | element 3 |
| 6 | 246.255 | 4.95 | air |  |
| 7 | 82.92 | 6.5 | 1.80518 / 25.4 | element 4 |
| 8 | 476.18 | d8 | air |  |
| 9 | 80.606 | 6 | 1.7725 / 49.6 | element 5 |
| 10 | -448.217 | 0.2 | air |  |
| 11 | 78.398 | 4.3 | 1.67 / 57.4 | element 6 |
| 12 | 133.508 | 0.2 | air |  |
| 13 | 58.415 | 4.2 | 1.6968 / 55.5 | element 7 |
| 14 | 107.304 | 7.28 | air |  |
| 15 | -193.509 | 12 | 1.80518 / 25.4 | element 8 |
| 16 | 44.121 | 6.16 | air |  |
| 17 | 246.478 | 5 | 1.67 / 57.4 | element 9 |
| 18 | -65.697 | d18 | air |  |
| 19 | 5400.802 | 4.2 | 1.59551 / 39.2 | element 10 |
| 20 | -79.115 | 0.2 | air |  |
| 21 | -89.33 | 2 | 1.816 / 46.6 | element 11 |
| 22 | 61.503 | 1.2 | air |  |
| 23 | 75.508 | 4.5 | 1.804 / 46.6 | element 12 |
| 24 | -323.125 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70 | mm | 0.28 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 136 | mm | 0.544 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent numbers the extra lens with primes. Here the surfaces are counted through, so the later
  numbers are two higher than in the patent.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.012 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
