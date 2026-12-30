# Zoom lens, 8 elements, 5.28 to 13.5 mm, f/2.8 to 5.1

- lens: US6268964B1/embodiment-1
- source: US6268964B1
- example: Embodiment 1, tables 1 and 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: infinity
- focal_length_mm: 5.28 to 13.5
- f_number: 2.8 to 5.1
- half_field_deg: 33.4 to 13.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Step zoom lens". It has 8
elements and 1 aspheric surface. The focal length is 5.28 to 13.5 mm at f/2.8 to 5.1, with a half
field of 33.4 to 13.8 degrees. The table gives 7 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.28 | 2.8 | 33.4 | 13.016 | 8.99 | 5.752 | 0.0009498437 |
| 2 | 6.65 | 3.1 | 27.2 | 8.282 | 7.698 | 7.044 | 0.001234771 |
| 3 | 8.02 | 3.3 | 22.8 | 5.607 | 6.406 | 8.336 | 0.001481166 |
| 4 | 9.39 | 3.7 | 19.6 | 4.09 | 5.114 | 9.628 | 0.001519884 |
| 5 | 10.76 | 4.1 | 17.2 | 3.288 | 3.822 | 10.92 | 0.001729265 |
| 6 | 12.13 | 4.5 | 15.3 | 2.959 | 2.53 | 12.212 | 0.001954806 |
| 7 | 13.5 | 5.1 | 13.8 | 2.959 | 1.238 | 13.504 | 0.002195791 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.001 | 1.3 | 1.83481 / 42.7 | element 1 |
| 2 | 9.519 | 3.064 | air |  |
| 3 | -78.783 | 2.111 | 1.80518 / 25.4 | element 2 |
| 4 | -18.069 | 0.5 | air |  |
| 5 | -50.606 | 1.1 | 1.834 / 37.2 | element 3 |
| 6 | 8.208 | 1.724 | air |  |
| 7 | 10.277 | 2.2 | 1.80518 / 25.4 | element 4 |
| 8 | 28.368 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 8.837 | 2.391 | 1.6516 / 58.5 | element 5 |
| 11 | 66.089 | 0.123 | air |  |
| 12 | 10.132 | 2.892 | 1.58913 / 61.2 | element 6 |
| 13 | -26.075 | 0.438 | air |  |
| 14 | -16.474 | 1.2 | 1.80518 / 25.4 | element 7 |
| 15 | 12.656 | 1.875 | air |  |
| 16 | 23.608 | 1.827 | 1.6691 / 55.4 | element 8, asphere |
| 17 | -53.449 | d17 | air |  |
| 18 | infinity | 5 | 1.51633 / 64.1 | filters as one block |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | -7.345E-04 | -1.27E-05 | -2.706E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.28 | mm | 0.0211 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_2 | focal length | position 2 | 6.65 | mm | 0.0266 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_3 | focal length | position 3 | 8.02 | mm | 0.0321 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_4 | focal length | position 4 | 9.39 | mm | 0.0376 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_5 | focal length | position 5 | 10.76 | mm | 0.043 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_6 | focal length | position 6 | 12.13 | mm | 0.0485 | printed | Embodiment 1, tables 1 and 2, in text.md |
| f_7 | focal length | position 7 | 13.5 | mm | 0.054 | printed | Embodiment 1, tables 1 and 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
