# Zoom lens, 9 elements, 36.0441 to 78.0071 mm, f/3.6 to 7.7

- lens: US4998808A/example-3
- source: US4998808A
- example: Example 3 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.0441 to 78.0071
- f_number: 3.6 to 7.7
- half_field_deg: 30.7 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.0441 to 78.0071 mm at f/3.6 to 7.7, with a half
field of 30.7 to 15.55 degrees. The table gives 3 positions.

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
| 1 | 36.0441 | 3.6 | 30.7 | 2.6064 | 10.8398 | 9.3796 |
| 2 | 55.0948 | not given | not given | 2.6064 | 4.8908 | 27.6287 |
| 3 | 78.0071 | 7.7 | 15.55 | 2.6064 | 1.5848 | 49.577 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.433 | 2.9 | 1.53172 / 49.1 | element 1 |
| 2 | 64.652 | 1.8 | air |  |
| 3 | -28.785 | 2 | 1.79631 / 40.9 | element 2 |
| 4 | 18.781 | 2 | air |  |
| 5 | 32.171 | 4.5 | 1.60342 / 38.1 | element 3 |
| 6 | -54.513 | 0.6 | air |  |
| 7 | 39.143 | 4.6 | 1.56883 / 56 | element 4 |
| 8 | -10.223 | 1.7 | 1.79504 / 28.6 | element 5 |
| 9 | -16.962 | d9 | air |  |
| 10 | 145.857 | 1.2 | 1.60311 / 60.7 | element 6 |
| 11 | -145.856 | d11 | air |  |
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
| f_1 | focal length | position 1 | 36.0441 | mm | 0.144 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3796 | mm | 0.2162646 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 55.0948 | mm | 0.22 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.6287 | mm | 0.3305688 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 78.0071 | mm | 0.312 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.577 | mm | 0.4680426 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
