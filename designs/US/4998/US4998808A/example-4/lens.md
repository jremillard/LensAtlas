# Zoom lens, 9 elements, 36.044 to 78.0066 mm, f/3.6 to 7.7

- lens: US4998808A/example-4
- source: US4998808A
- example: Example 4 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.044 to 78.0066
- f_number: 3.6 to 7.7
- half_field_deg: 30.45 to 15.55
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 9 elements with
spherical surfaces only. The focal length is 36.044 to 78.0066 mm at f/3.6 to 7.7, with a half field
of 30.45 to 15.55 degrees. The table gives 3 positions.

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
| 1 | 36.044 | 3.6 | 30.45 | 2.6928 | 10.8399 | 9.3795 |
| 2 | 55.0945 | not given | not given | 2.6928 | 4.8909 | 27.6285 |
| 3 | 78.0066 | 7.7 | 15.55 | 2.6928 | 1.5849 | 49.5766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.966 | 2.9 | 1.54814 / 45.9 | element 1 |
| 2 | 38.705 | 1.8 | air |  |
| 3 | -25.215 | 2 | 1.79631 / 40.9 | element 2 |
| 4 | 18.736 | 0.3 | air |  |
| 5 | 25.395 | 6 | 1.58144 / 40.8 | element 3 |
| 6 | -40.028 | 0.6 | air |  |
| 7 | 30.293 | 4.6 | 1.56883 / 56 | element 4 |
| 8 | -10.922 | 1.7 | 1.79504 / 28.8 | element 5 |
| 9 | -17.826 | d9 | air |  |
| 10 | 145.93 | 1.2 | 1.60342 / 38.1 | element 6 |
| 11 | -145.933 | d11 | air |  |
| 12 | -37.348 | 2.7 | 1.79504 / 28.6 | element 7 |
| 13 | -16.086 | 1.7 | air |  |
| 14 | -15.768 | 1.2 | 1.80384 / 33.9 | element 8 |
| 15 | -37.517 | 2.3 | air |  |
| 16 | -14.368 | 1.3 | 1.79668 / 45.4 | element 9 |
| 17 | -63.175 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.044 | mm | 0.144 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.3795 | mm | 0.216264 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 55.0945 | mm | 0.22 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 27.6285 | mm | 0.330567 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 78.0066 | mm | 0.312 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.5766 | mm | 0.4680396 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
