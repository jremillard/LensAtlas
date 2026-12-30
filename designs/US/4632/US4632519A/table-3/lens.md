# Zoom lens, 18 elements, 36.1 to 194 mm, f/3.5 to 4.5

- lens: US4632519A/table-3
- source: US4632519A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 194
- f_number: 3.5 to 4.5
- half_field_deg: 30.89 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens including a wide angle of view". It has
18 elements with spherical surfaces only. The focal length is 36.1 to 194 mm at f/3.5 to 4.5, with a
half field of 30.89 to 6.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 36.1 | 3.5 | 30.89 | 2.46 | 18.37 | 18.28 | 48.53 |
| 2 | 84 | not given | 14.42 | 21.87 | 8.7 | 8.54 | 73.5 |
| 3 | 194 | 4.5 | 6.35 | 36.95 | -0.01 | 2.17 | 89.79 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 268.4 | 1.3 | 1.805 / 25.4 | element 1 |
| 2 | 69.1 | 7.5 | 1.498 / 82.3 | element 2 |
| 3 | -122.2 | 0.1 | air |  |
| 4 | 49.8 | 3.6 | 1.84 / 43.3 | element 3 |
| 5 | 122.4 | d5 | air |  |
| 6 | 101.9 | 0.9 | 1.903 / 35.8 | element 4 |
| 7 | 24.4 | 3.4 | air |  |
| 8 | 153.4 | 4.4 | 1.861 / 23 | element 5 |
| 9 | -21.9 | 0.9 | 1.877 / 38.1 | element 6 |
| 10 | 88.3 | 3.1 | air |  |
| 11 | -25.5 | 0.9 | 1.744 / 45.1 | element 7 |
| 12 | 38.5 | 3.7 | 1.861 / 23 | element 8 |
| 13 | -591.6 | d13 | air |  |
| 14 | -4145 | 3.8 | 1.498 / 82.3 | element 9 |
| 15 | -40.1 | 0.1 | air |  |
| 16 | 36.3 | 4.1 | 1.498 / 82.3 | element 10 |
| 17 | -114.4 | 1.5 | air |  |
| 18 | -44.1 | 1 | 1.861 / 23 | element 11 |
| 19 | -80.9 | d19 | air |  |
| 20 | infinity | 0.8 | air | stop |
| 21 | 119 | 1.3 | 1.767 / 46.8 | element 12 |
| 22 | 37.3 | 4.2 | 1.517 / 64.1 | element 13 |
| 23 | -79.6 | 0.1 | air |  |
| 24 | 36.9 | 4.5 | 1.62 / 60.3 | element 14 |
| 25 | infinity | 7 | air |  |
| 26 | -96.8 | 1 | 1.773 / 49.4 | element 15 |
| 27 | 34.9 | 4.2 | air |  |
| 28 | -179.9 | 3.4 | 1.518 / 60.3 | element 16 |
| 29 | -41.3 | 0.1 | air |  |
| 30 | 66.8 | 8 | 1.518 / 58.9 | element 17 |
| 31 | -34.5 | 1 | 1.797 / 45.5 | element 18 |
| 32 | -103.5 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.022 | printed | TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 48.53 | mm | 1.6 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 84 | mm | 0.022 | printed | TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 73.5 | mm | 1.6 | printed | TABLE 3 in text.md |
| f_3 | focal length | position 3 | 194 | mm | 0.022 | printed | TABLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 89.79 | mm | 1.6 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is printed as 0.8 mm in front of lens L_9. It is a row of its own here, so the later
  surfaces count one higher than in the patent.
- The indexes are printed with three decimals only. The calculated focal lengths and image distances
  are up to 2 percent longer than the printed ones. The images are sharp at all positions, so no
  misprint is suspected.
- Space d13 at the long focal length is printed as -0.01.
- The half fields are calculated from the printed image height 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
