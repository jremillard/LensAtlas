# Zoom lens, 9 elements, 36.0437 to 78.0057 mm, f/3.6 to 7.7

- lens: US4998808A/example-2
- source: US4998808A
- example: Example 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0437 to 78.0057
- f_number: 3.6 to 7.7
- half_field_deg: 30.6 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.0437 to 78.0057 mm at f/3.6 to 7.7, with a half
field of 30.6 to 15.55 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 36.0437 | 3.6 | 30.6 | 2.6195 | 10.8185 | 9.3794 |
| 2 | 55.094 | not given | not given | 2.6195 | 4.8695 | 27.6282 |
| 3 | 78.0057 | 7.7 | 15.55 | 2.6195 | 1.5635 | 49.576 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.334 | 2.55 | 1.51454 / 54.6 | element 1 |
| 2 | 30.012 | 2.4 | air |  |
| 3 | -15.872 | 1.5 | 1.78797 / 47.5 | element 2 |
| 4 | infinity | 1 | air |  |
| 5 | infinity | 1.3 | 1.78797 / 47.5 | element 3 |
| 6 | 20.195 | 3.9 | 1.48749 / 70.2 | element 4 |
| 7 | -13.386 | 0.15 | air |  |
| 8 | 20.19 | 3.2 | 1.48749 / 70.2 | element 5 |
| 9 | -56.685 | d9 | air |  |
| 10 | 124.972 | 1.2 | 1.5168 / 64.1 | element 6 |
| 11 | -124.972 | d11 | air |  |
| 12 | -37.346 | 2.7 | 1.79504 / 28.6 | element 7 |
| 13 | -16.086 | 1.7 | air |  |
| 14 | -15.768 | 1.2 | 1.80384 / 33.9 | element 8 |
| 15 | -37.517 | 2.3 | air |  |
| 16 | -14.368 | 1.3 | 1.79668 / 45.4 | element 9 |
| 17 | -63.175 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.0437 | mm | 0.144 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3794 | mm | 0.2162622 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 55.094 | mm | 0.22 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.6282 | mm | 0.330564 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 78.0057 | mm | 0.312 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.576 | mm | 0.4680342 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
