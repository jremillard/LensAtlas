# Zoom lens, 12 elements, 36 to 131 mm, f/4.6 to 5.84

- lens: US5272565A/example-4
- source: US5272565A
- example: Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.6 to 5.84
- half_field_deg: 31 to 9.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 36 to 131 mm at f/4.6 to 5.84, with a
half field of 31 to 9.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d21 | d27 |
|---|---|---|---|---|---|---|
| 1 | 36 | 4.6 | 31 | 2.7 | 20.391 | 4.135 |
| 2 | 68.7 | 5.2 | 17.48 | 20.015 | 8.9 | 24.866 |
| 3 | 131 | 5.84 | 9.38 | 32.197 | 0.682 | 60.525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -114.2091 | 2 | 1.85026 / 32.28 | element 1 |
| 2 | 63.9089 | 0.8 | air |  |
| 3 | 84.6378 | 5 | 1.60311 / 60.7 | element 2 |
| 4 | -100.8314 | 0.1 | air |  |
| 5 | 48.3639 | 5 | 1.589 / 48.61 | element 3 |
| 6 | -148.298 | d6 | air |  |
| 7 | -81.8877 | 1.2 | 1.7725 / 49.66 | element 4 |
| 8 | 22.9828 | 1.6657 | air |  |
| 9 | 32.4022 | 3.6565 | 1.84666 / 23.78 | element 5 |
| 10 | -289.3354 | 1 | air |  |
| 11 | infinity | 22 | 1.51633 / 64.15 | filter or cover plate |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 131.6856 | 4 | 1.58913 / 61.18 | element 6 |
| 15 | -25.7432 | 1 | air |  |
| 16 | -20.3621 | 1.2 | 1.84666 / 23.88 | element 7 |
| 17 | 805.0231 | 0.8833 | air |  |
| 18 | -194.007 | 3.4653 | 1.66672 / 48.32 | element 8 |
| 19 | -26.3769 | 0.1 | air |  |
| 20 | 110.5014 | 3.6512 | 1.60729 / 49.19 | element 9 |
| 21 | -36.8936 | d21 | air |  |
| 22 | -157.6511 | 3.6687 | 1.78472 / 25.68 | element 10 |
| 23 | -34.502 | 0.1 | air |  |
| 24 | -80.3909 | 1.8395 | 1.734 / 51.49 | element 11 |
| 25 | 100.9734 | 7 | air |  |
| 26 | -19.3945 | 2.0501 | 1.7725 / 49.66 | element 12 |
| 27 | -176.3621 | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 4.135 | mm | 0.216 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 68.7 | mm | 0.275 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 24.866 | mm | 0.4122 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 60.525 | mm | 0.786 | printed | Example 4 in text.md |
| f_g1 | focal length, surfaces 1 to 6 |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| f_g2 | focal length, surfaces 7 to 21 |  | 32 | mm | 0.128 | printed | lens table of Example 4 in text.md |
| f_g3 | focal length, surfaces 22 to 27 |  | -30 | mm | 0.12 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 10 is -289.3354, the
  patent text has -89.3354. With this number the printed focal lengths and back focuses follow at
  all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
