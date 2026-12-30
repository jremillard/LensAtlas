# Zoom lens, 17 elements, 36.41 to 193.96 mm, f/3.5 to 4.5

- lens: US4632519A/table-1
- source: US4632519A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.41 to 193.96
- f_number: 3.5 to 4.5
- half_field_deg: 14.42 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens including a wide angle of view". It has
17 elements with spherical surfaces only. The focal length is 36.41 to 193.96 mm at f/3.5 to 4.5,
with a half field of 14.42 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 36.41 | 3.5 | not given | 2.3 | 18.92 | 18.31 | 53.15 |
| 2 | 84 | not given | 14.42 | 21.71 | 9.25 | 8.57 | 78.12 |
| 3 | 193.96 | 4.5 | 6.35 | 36.79 | 0.54 | 2.2 | 94.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 219.97 | 1.3 | 1.805 / 25.4 | element 1 |
| 2 | 69.27 | 8 | 1.498 / 82.3 | element 2 |
| 3 | -129.41 | 0.1 | air |  |
| 4 | 50.6 | 4 | 1.797 / 45.5 | element 3 |
| 5 | 129.98 | d5 | air |  |
| 6 | 121.12 | 1.3 | 1.903 / 35.8 | element 4 |
| 7 | 23.54 | 2.8 | air |  |
| 8 | 301.35 | 4.2 | 1.861 / 23 | element 5 |
| 9 | -28.77 | 1.1 | 1.877 / 38.1 | element 6 |
| 10 | 189.86 | 2.7 | air |  |
| 11 | -25.19 | 1 | 1.713 / 54 | element 7 |
| 12 | 32.36 | 2.8 | 1.861 / 23 | element 8 |
| 13 | 682.84 | d13 | air |  |
| 14 | -260.75 | 3.3 | 1.517 / 64.1 | element 9 |
| 15 | -41.85 | 0.1 | air |  |
| 16 | 37.74 | 4.5 | 1.519 / 70.1 | element 10 |
| 17 | -59.29 | 1 | air |  |
| 18 | -41.97 | 1 | 1.861 / 23 | element 11 |
| 19 | -93.35 | d19 | air |  |
| 20 | infinity | 0.8 | air | stop |
| 21 | 74.81 | 3 | 1.517 / 64.1 | element 12 |
| 22 | -108.74 | 0.1 | air |  |
| 23 | 42.6 | 3.9 | 1.62 / 60.3 | element 13 |
| 24 | 86.9 | 7 | air |  |
| 25 | -103.53 | 2 | 1.796 / 41 | element 14 |
| 26 | 37.43 | 2.5 | air |  |
| 27 | -253.2 | 2.5 | 1.517 / 64.1 | element 15 |
| 28 | -49.39 | 0.1 | air |  |
| 29 | 81.93 | 6.5 | 1.518 / 59 | element 16 |
| 30 | -23.95 | 1 | 1.788 / 47.5 | element 17 |
| 31 | -45.57 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 53.15 | mm | 1.6 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 84 | mm | 0.022 | printed | TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 78.12 | mm | 1.6 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 193.96 | mm | 0.022 | printed | TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 94.41 | mm | 1.6 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is printed as 0.8 mm in front of lens L_9. It is a row of its own here, so the later
  surfaces count one higher than in the patent.
- The indexes are printed with three decimals only. The calculated focal lengths and image distances
  are up to 2 percent longer than the printed ones. The images are sharp at all positions, so no
  misprint is suspected.
- The number after f_W is missing in the text. Tables 2 and 3 print 36.1 mm.
- The half fields are calculated from the printed image height 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
