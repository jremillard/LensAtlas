# Zoom lens, 16 elements, 8.3 to 94.13 mm, f/1.44 to 2.57

- lens: US5061051A/example-8
- source: US5061051A
- example: Example 8, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.3 to 94.13
- f_number: 1.44 to 2.57
- half_field_deg: 27.15 to 2.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Compact zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 8.3 to 94.13 mm at f/1.44 to 2.57, with a half field of
27.15 to 2.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 1.6 behind surface 17, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 8.3 | 1.44 | 27.15 | 1.0000 | 33.2947 | 3.0053 | 6.61484 |
| 2 | 29.11 | not given | not given | 23.2360 | 6.9882 | 7.0758 | 6.614797 |
| 3 | 94.13 | 2.57 | 2.35 | 33.7000 | 2.9996 | 0.6004 | 6.614042 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 142.695 | 1.3 | 1.78472 / 25.7 | element 1 |
| 2 | 41.824 | 7.7 | 1.62299 / 58.2 | element 2 |
| 3 | -138.463 | 0.2 | air |  |
| 4 | 38.863 | 4.1 | 1.6935 / 53.2 | element 3 |
| 5 | 125.572 | d5 | air |  |
| 6 | 58.481 | 0.7 | 1.7725 / 49.6 | element 4 |
| 7 | 13.27 | 4.2 | air |  |
| 8 | -16.838 | 0.65 | 1.6968 / 55.5 | element 5 |
| 9 | 16.838 | 2.2 | 1.84666 / 23.8 | element 6 |
| 10 | 328.952 | d10 | air |  |
| 11 | -21.975 | 0.75 | 1.7725 / 49.6 | element 7 |
| 12 | 154.386 | 1.45 | 1.84666 / 23.8 | element 8 |
| 13 | -154.386 | d13 | air |  |
| 14 | -475.822 | 2.55 | 1.58913 / 61.2 | element 9 |
| 15 | -37.653 | 0.2 | air |  |
| 16 | 280.933 | 4.3 | 1.58913 / 61.2 | element 10 |
| 17 | -26.643 | 4.4 | air |  |
| 18 | 33.503 | 4.2 | 1.65844 / 50.9 | element 11 |
| 19 | -76.621 | 1.5 | air |  |
| 20 | -30.745 | 0.8 | 1.84666 / 23.8 | element 12 |
| 21 | 1191.222 | 0.2 | air |  |
| 22 | 21.148 | 3.1 | 1.48749 / 70.2 | element 13 |
| 23 | 57.193 | 13.96 | air |  |
| 24 | 53.869 | 2.3 | 1.48749 / 70.2 | element 14 |
| 25 | -53.869 | 0.2 | air |  |
| 26 | 23.992 | 0.7 | 1.834 / 58.2 | element 15 |
| 27 | 9.871 | 2.68 | air |  |
| 28 | 12.486 | 4 | 1.58913 / 61.2 | element 16 |
| 29 | -101.531 | 4.65 | air |  |
| 30 | infinity | 5.1 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.3 | mm | 0.05 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 29.11 | mm | 0.116 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 94.13 | mm | 0.377 | printed | lens table of Example 8 in text.md |
| bf_1 | back focal length, from the last surface | position 1 | 6.62 | mm | 0.03 | printed | lens table of Example 8 in text.md |
| f_g1 | focal length, first group, surfaces 1 to 5 |  | 53.84 | mm | 0.431 | printed | lens table of Example 8 in text.md |
| f_g2 | focal length, second group, surfaces 6 to 10 |  | -11.6 | mm | 0.0928 | printed | lens table of Example 8 in text.md |
| f_g3 | focal length, third group, surfaces 11 to 13 |  | -34.54 | mm | 0.276 | printed | lens table of Example 8 in text.md |
| f_g4 | focal length, fourth group, surfaces 14 to 17 |  | 26.57 | mm | 0.213 | printed | lens table of Example 8 in text.md |
| f_g5 | focal length, fifth group, surfaces 18 to 29 |  | 34.08 | mm | 0.273 | printed | lens table of Example 8 in text.md |
| f_g51 | focal length, front part of the fifth group, surfaces 18 to 23 |  | 63.53 | mm | 0.508 | printed | lens table of Example 8 in text.md |
| f_g52 | focal length, rear part of the fifth group, surfaces 24 to 29 |  | 38.98 | mm | 0.312 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent prints a back focal length of 6.62 mm (from the last surface of the table), a total
  length of 122.00 mm and the exit pupil -146.2 mm from the image.
- Element 14 (surface 26) is printed with index 1.83400 and Abbe number 58.2. The glass with this
  index in the other examples has 37.2. Left as printed.
