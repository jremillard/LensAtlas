# Zoom lens, 17 elements, 5.7 to 70 mm, f/1.4

- lens: US4135786A/example-1
- source: US4135786A
- example: Example 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.7 to 70
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 5.7 to 70 mm at f/1.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 21. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d8 | d13 | d15 | d20 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 5.7 | 1.4 | 0.4917 | 26.434 | 37.8258 | 1.8722 | 8.295085 |
| 2 | 29 | 1.4 | 24.8117 | 11.234 | 14.9183 | 15.6597 | 8.294826 |
| 3 | 70 | 1.4 | 32.3317 | 9.034 | 0.857 | 24.4009 | 8.288984 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -378.222 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 92 | 0.85 | air |  |
| 3 | 111.49 | 8.32 | 1.60311 / 60.7 | element 2 |
| 4 | -183.481 | 0.15 | air |  |
| 5 | 84.501 | 7.02 | 1.60311 / 60.7 | element 3 |
| 6 | -585.935 | 0.15 | air |  |
| 7 | 52.4202 | 6.12 | 1.6968 / 55.5 | element 4 |
| 8 | 171.871 | d8 | air |  |
| 9 | 81.7551 | 1 | 1.804 / 46.6 | element 5 |
| 10 | 17.009 | 6.43 | air |  |
| 11 | -30.4226 | 0.68 | 1.804 / 46.6 | element 6 |
| 12 | 19.722 | 6.17 | 1.92286 / 21.3 | element 7 |
| 13 | 300.52 | d13 | air |  |
| 14 | -22.044 | 3.03 | 1.60311 / 60.7 | element 8 |
| 15 | -29.1956 | d15 | air |  |
| 16 | -239.781 | 4.6 | 1.6968 / 55.5 | element 9 |
| 17 | -36.475 | 0.15 | air |  |
| 18 | 44.6965 | 7.23 | 1.6516 / 58.6 | element 10 |
| 19 | -29.7397 | 0.8 | 1.80518 / 25.4 | element 11 |
| 20 | -101.31 | d20 | air |  |
| 21 | -27.6207 | 0.8 | 1.60311 / 60.7 | element 12 |
| 22 | 172.266 | 1.5 | air |  |
| 23 | infinity | 11 | 1.63854 / 55.4 | element 13 |
| 24 | infinity | 5.5 | air |  |
| 25 | 47.7667 | 2.85 | 1.8061 / 40.9 | element 14 |
| 26 | -51.5094 | 0.15 | air |  |
| 27 | 11.4457 | 4.12 | 1.6516 / 58.6 | element 15 |
| 28 | 72.7306 | 1.58 | air |  |
| 29 | 154.928 | 0.7 | 1.80518 / 25.4 | element 16 |
| 30 | 8.1 | 7.85 | air |  |
| 31 | 15.51 | 2 | 1.60311 / 60.7 | element 17 |
| 32 | -173.896 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.7 | mm | 1 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 29 | mm | 1 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 1 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image stays at the same distance (8.29) at all three positions, which shows that the table is
  intact. The printed focal lengths are rounded; the table gives 5.85, 29.01 and 69.08.
- The patent places the diaphragm between surfaces 20 and 21, in a moving space, without its
  distance.
- Surfaces 23 and 24 are a glass block, probably the beam splitter of the finder.
- The middle focal length is printed as "2.9". Used: 29; the table gives 29.01.
- The table was read by an AI from the text of the patent and traced before it was taken.
