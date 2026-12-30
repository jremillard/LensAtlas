# Zoom lens, 17 elements, 7.22 to 67.9 mm, f/1.2 to 1.4

- lens: US5223979A/example-1
- source: US5223979A
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.22 to 67.9
- f_number: 1.2 to 1.4
- half_field_deg: 30 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 7.22 to 67.9 mm at f/1.2 to 1.4, with a half field of
30 to 3.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 7.22 | 1.2 | 30 | 0.8 | 51.2 | 0.6 | 13.87809 |
| 2 | 22 | not given | not given | 30.9 | 16.1 | 5.7 | 13.83682 |
| 3 | 67.9 | 1.4 | 3.3 | 47 | 3.9 | 1.8 | 13.82513 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 57.855 | 5.47 | air |  |
| 3 | 124 | 5.9 | 1.6968 / 55.5 | element 2 |
| 4 | -265 | 0.1 | air |  |
| 5 | 49.497 | 9.47 | 1.6968 / 55.5 | element 3 |
| 6 | -957.523 | d6 | air |  |
| 7 | 148 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | 12.8 | 5.57 | air |  |
| 9 | -36.2501 | 1 | 1.7725 / 49.6 | element 5 |
| 10 | 51.2121 | 0.1 | air |  |
| 11 | 27.404 | 3.15 | 1.84666 / 23.9 | element 6 |
| 12 | 2100 | d12 | air |  |
| 13 | -27.45 | 1.2 | 1.6968 / 55.5 | element 7 |
| 14 | -161.88 | d14 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 | element 8 |
| 16 | infinity | 4.06 | air |  |
| 17 | 412.637 | 4.7 | 1.7725 / 49.6 | element 9 |
| 18 | -36.621 | 0.1 | air |  |
| 19 | 69.064 | 3.64 | 1.6968 / 55.5 | element 10 |
| 20 | -118.6551 | 0.1 | air |  |
| 21 | 27.153 | 2.921 | 1.6968 / 55.5 | element 11 |
| 22 | 45.212 | 4.62 | air |  |
| 23 | -34.9331 | 1.2 | 1.84666 / 23.9 | element 12 |
| 24 | -1517.673 | 7.03 | air |  |
| 25 | 53.551 | 5.28 | 1.58144 / 40.8 | element 13 |
| 26 | -73.752 | 0.1 | air |  |
| 27 | 47.484 | 3.47 | 1.60311 / 60.7 | element 14 |
| 28 | -112.399 | 0.1 | air |  |
| 29 | 23.01 | 1.2 | 1.84666 / 23.9 | element 15 |
| 30 | 11.718 | 1.22 | air |  |
| 31 | 13.432 | 4.22 | 1.48749 / 70.2 | element 16 |
| 32 | 82.239 | 0.61 | air |  |
| 33 | infinity | 4.7 | 1.49782 / 66.8 | element 17 |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.22 | mm | 0.0289 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 22 | mm | 0.088 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not place it. Surface 17, the front of the fixed rear group, is a guess: with
  it the full field gets through the lens at both ends.
- The index of the element between surfaces 13 and 14 is printed as 1.6980 with the Abbe number
  55.5; all other elements of this Abbe number have 1.69680.
- The Abbe number 55.5 behind surface 2, which is an air space, belongs to no glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
