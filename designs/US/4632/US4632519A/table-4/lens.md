# Zoom lens, 16 elements, 36.2 to 103 mm, f/3.5 to 4.5

- lens: US4632519A/table-4
- source: US4632519A
- example: TABLE 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 103
- f_number: 3.5 to 4.5
- half_field_deg: 30.82 to 11.84
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K.K. from the patent "Zoom lens including a wide angle of view". It has
16 elements with spherical surfaces only. The focal length is 36.2 to 103 mm at f/3.5 to 4.5, with a
half field of 30.82 to 11.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 30.82 | 0.98 | 12.52 | 10.04 | 52.36 |
| 2 | 60 | not given | 19.8 | 10.62 | 6.77 | 6.16 | 65.3 |
| 3 | 103 | 4.5 | 11.84 | 19.77 | 1.49 | 2.28 | 78.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 150.69 | 1.3 | 1.805 / 25.3 | element 1 |
| 2 | 58.13 | 0.4 | air |  |
| 3 | 66.23 | 6.2 | 1.603 / 60.6 | element 2 |
| 4 | -128.09 | 0.1 | air |  |
| 5 | 33.14 | 3.9 | 1.603 / 60.6 | element 3 |
| 6 | 67.54 | d6 | air |  |
| 7 | 62.79 | 1 | 1.796 / 45.5 | element 4 |
| 8 | 17.07 | 3 | air |  |
| 9 | -213.87 | 3.5 | 1.805 / 25.3 | element 5 |
| 10 | -20.49 | 1 | 1.796 / 45.5 | element 6 |
| 11 | -194.15 | 2.7 | air |  |
| 12 | -21.48 | 1 | 1.713 / 53.9 | element 7 |
| 13 | 17.23 | 3.5 | 1.796 / 40.9 | element 8 |
| 14 | -696.58 | d14 | air |  |
| 15 | 122.05 | 4 | 1.713 / 53.9 | element 9 |
| 16 | -24.8 | 0.4 | air |  |
| 17 | -21.54 | 1 | 1.805 / 25.3 | element 10 |
| 18 | -38.91 | 0.1 | air |  |
| 19 | 35.07 | 2 | 1.568 / 56 | element 11 |
| 20 | 72.08 | d20 | air |  |
| 21 | infinity | 0.8 | air | stop |
| 22 | 21.96 | 4 | 1.563 / 60.8 | element 12 |
| 23 | 34.58 | 1.5 | 1.796 / 45.5 | element 13 |
| 24 | 20.5 | 2 | air |  |
| 25 | 104.25 | 4 | 1.518 / 60.3 | element 14 |
| 26 | -31.38 | 0.1 | air |  |
| 27 | -95.95 | 5.5 | 1.563 / 60.8 | element 15 |
| 28 | -16.37 | 1.4 | 1.796 / 40.9 | element 16 |
| 29 | -45.88 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.022 | printed | TABLE 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 52.36 | mm | 1.6 | printed | TABLE 4 in text.md |
| f_2 | focal length | position 2 | 60 | mm | 0.022 | printed | TABLE 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 65.3 | mm | 1.6 | printed | TABLE 4 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.022 | printed | TABLE 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 78.24 | mm | 1.6 | printed | TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is printed as 0.8 mm in front of lens L_9. It is a row of its own here, so the later
  surfaces count one higher than in the patent.
- The indexes are printed with three decimals only. The calculated focal lengths and image distances
  are up to 0.7 percent longer than the printed ones. The images are sharp at all positions, so no
  misprint is suspected.
- The half fields are calculated from the printed image height 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
