# Zoom lens, 17 elements, 36.03 to 196.06 mm, f/3.5 to 4.5

- lens: US4789229A/embodiment-2
- source: US4789229A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.03 to 196.06
- f_number: 3.5 to 4.5
- half_field_deg: 31 to 6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements with
spherical surfaces only. The focal length is 36.03 to 196.06 mm at f/3.5 to 4.5, with a half field
of 31 to 6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.03 | 3.5 | 31 | 1.838 | 27.533 | 13.49 | 1.621 | 41.71529 |
| 2 | 85.8 | not given | not given | 31.599 | 14.994 | 8.546 | 19.073 | 41.71528 |
| 3 | 196.06 | 4.5 | 6 | 50.29 | 2.734 | 6.866 | 32.063 | 41.73943 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 338.0421 | 2.29 | 1.80518 / 25.43 | element 1 |
| 2 | 80.1411 | 7.98 | 1.603 / 65.43 | element 2 |
| 3 | -206.9613 | 0.2 | air |  |
| 4 | 61.7301 | 4.86 | 1.72 / 46.03 | element 3 |
| 5 | 161.6993 | d5 | air |  |
| 6 | 139.3636 | 1.42 | 1.804 / 46.57 | element 4 |
| 7 | 19.3118 | 5.0216 | air |  |
| 8 | -48.5652 | 1.39 | 1.788 / 47.38 | element 5 |
| 9 | 104.6611 | 0.1905 | air |  |
| 10 | 36.8874 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -63.2261 | 1.7 | air |  |
| 12 | -33.1461 | 1.39 | 1.7725 / 49.66 | element 7 |
| 13 | 742.7624 | d13 | air |  |
| 14 | infinity | 0.9524 | air | stop |
| 15 | 68.2937 | 4.7662 | 1.61272 / 58.75 | element 8 |
| 16 | -52.0579 | 0.19 | air |  |
| 17 | 69.9822 | 5.8049 | 1.51742 / 52.41 | element 9 |
| 18 | -33.1947 | 1.2981 | 1.7552 / 27.51 | element 10 |
| 19 | 13967.1813 | 1.4146 | air |  |
| 20 | 31.1511 | 4.9697 | 1.53172 / 48.9 | element 11 |
| 21 | 163.1427 | 8.7098 | air |  |
| 22 | -96.9439 | 1.6674 | 1.79952 / 42.24 | element 12 |
| 23 | 47.796 | d23 | air |  |
| 24 | 22894.428 | 3.75 | 1.51454 / 54.69 | element 13 |
| 25 | -41.8145 | 0.2 | air |  |
| 26 | 71.2165 | 7.2557 | 1.51742 / 52.41 | element 14 |
| 27 | -27.6015 | 1.2368 | air |  |
| 28 | -24.8181 | 1.46 | 1.834 / 37.16 | element 15 |
| 29 | -71.2266 | d29 | air |  |
| 30 | 220.962 | 3.55 | 1.5927 / 35.29 | element 16 |
| 31 | -93.2497 | 0.135 | air |  |
| 32 | -81.3107 | 2.14 | 1.7859 / 44.18 | element 17 |
| 33 | 1098.844 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.03 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 85.8 | mm | 0.343 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 196.06 | mm | 0.784 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 4 is 61.7301, the patent text has 6.7301. With it the
  printed focal lengths follow at all three positions, and the image stays at one place.
- Claim 8 prints the same lens with one other misprint (index 1.84 for the sixth surface).
- The table was read by an AI from the text of the patent and traced before it was taken.
