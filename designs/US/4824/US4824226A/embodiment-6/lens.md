# Zoom lens, 17 elements, 8.7 to 49.7 mm, f/1.22 to 1.78

- lens: US4824226A/embodiment-6
- source: US4824226A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.7 to 49.7
- f_number: 1.22 to 1.78
- half_field_deg: 25.5 to 4.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact zoom lens system for video
camera". It has 17 elements with spherical surfaces only. The focal length is 8.7 to 49.7 mm at
f/1.22 to 1.78, with a half field of 25.5 to 4.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 8.7 | 1.22 | 25.5 | 1 | 24.716 | 1.846 | 3.816391 |
| 2 | 20 | not given | not given | 13.459 | 10.477 | 3.626 | 3.816897 |
| 3 | 49.7 | 1.78 | 4.77 | 21.661 | 4.2 | 1.7 | 3.817769 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.11111 | 1.6 | 1.80518 / 25.43 | element 1 |
| 2 | 36.94311 | 7 | 1.5168 / 59.48 | element 2 |
| 3 | -68.57558 | 0.1 | air |  |
| 4 | 27.50053 | 4 | 1.713 / 53.93 | element 3 |
| 5 | 77.06421 | d5 | air |  |
| 6 | 277.75463 | 0.8 | 1.78831 / 47.32 | element 4 |
| 7 | 12.45305 | 3.2 | air |  |
| 8 | -16.0993 | 0.9 | 1.713 / 53.93 | element 5 |
| 9 | 14.08035 | 3.55 | 1.80518 / 25.43 | element 6 |
| 10 | -112.02519 | d10 | air |  |
| 11 | -21.44838 | 0.8 | 1.805 / 40.97 | element 7 |
| 12 | -231.70922 | d12 | air |  |
| 13 | 422.72931 | 4.4 | 1.713 / 53.93 | element 8 |
| 14 | -23.86806 | 0.1 | air |  |
| 15 | 58.06567 | 3.4 | 1.713 / 53.93 | element 9 |
| 16 | -65.20154 | 0.1 | air |  |
| 17 | infinity | 5 | 1.5168 / 64.12 | element 10 |
| 18 | infinity | 1.5 | air |  |
| 19 | infinity | 2.5 | air | stop |
| 20 | 29.24549 | 3.4 | 1.691 / 54.75 | element 11 |
| 21 | 123.85527 | 3 | air |  |
| 22 | -21.05501 | 1.1 | 1.80518 / 25.43 | element 12 |
| 23 | -116.48536 | 9 | air |  |
| 24 | 64.19676 | 3.8 | 1.691 / 54.75 | element 13 |
| 25 | -31.37041 | 0.1 | air |  |
| 26 | 26.73822 | 1 | 1.80518 / 25.43 | element 14 |
| 27 | 13.1744 | 3.6 | air |  |
| 28 | 19.12575 | 4.5 | 1.713 / 53.93 | element 15 |
| 29 | -111.01341 | 6.56 | air |  |
| 30 | infinity | 2.5 | 1.5168 / 64.12 | element 16 |
| 31 | infinity | 3.83 | air |  |
| 32 | infinity | 1.5 | 1.5168 / 64.12 | element 17 |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.7 | mm | 0.0348 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 49.7 | mm | 0.199 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 13 is printed as -422.72931. With a plus sign the image stays in place at
  all three positions and the focal lengths in the head of the table, 8.7 and 49.7, follow.
- The table of the variable spaces prints the focal lengths 9.25, 22.0 and 52.5, which belong to the
  other embodiments; the head of the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
