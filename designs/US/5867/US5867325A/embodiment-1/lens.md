# Wide-angle zoom lens for a compact camera, 10 elements, 28.8 to 80.6862 mm, f/3.54 to 7

- lens: US5867325A/embodiment-1
- source: US5867325A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 80.6862
- f_number: 3.54 to 7
- half_field_deg: 37.705 to 14.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a compact camera on 35 mm film, with a field of about 75 degrees at the
short end. Groups of negative, positive and negative power. 10 elements, all surfaces spherical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.54 | 37.705 | 19.1553 | 9.7465 | 12.9019 |
| 2 | 44.8257 | 4.78 | 25.34 | 10.2316 | 6.843 | 25.7915 |
| 3 | 80.6862 | 7 | 14.75 | 1.9211 | 4.4726 | 51.8792 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 998.8858 | 1.409 | 1.79668 / 45.37 | element 1 |
| 2 | 17.5826 | 4.681 | air |  |
| 3 | 21.8995 | 3.842 | 1.80458 / 25.50 | element 2 |
| 4 | 43.0166 | d4 | air |  |
| 5 | 27.7367 | 3.842 | 1.51680 / 64.10 | element 3 |
| 6 | -26.015 | 1.281 | 1.86074 / 23.01 | element 4 |
| 7 | -43.9216 | 2.561 | air |  |
| 8 | 13.8897 | 3.051 | 1.58913 / 61.09 | element 5 |
| 9 | 76.7671 | 0.837 | air |  |
| 10 | -86.9191 | 1.025 | 1.80384 / 33.89 | element 6 |
| 11 | 14.9793 | 0.897 | air |  |
| 12 | 26.704 | 4.007 | 1.62606 / 39.15 | element 7 |
| 13 | -14.4413 | 1.281 | 1.79668 / 45.37 | element 8 |
| 14 | -25.3154 | 0.64 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | -54.3114 | 2.305 | 1.58144 / 40.76 | element 9 |
| 17 | -19.4416 | 4.07 | air |  |
| 18 | -12.6007 | 1.537 | 1.77279 / 49.45 | element 10 |
| 19 | -104.8258 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.1152 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 44.8257 | mm | 0.1793 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 80.6862 | mm | 0.3227 | printed | Table 1 in text.md |
| bf_1 | back focal distance | position 1 | 12.9019 | mm | 0.03 | printed | Table 1 in text.md |
| bf_2 | back focal distance | position 2 | 25.7915 | mm | 0.039 | printed | Table 1 in text.md |
| bf_3 | back focal distance | position 3 | 51.8792 | mm | 0.078 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -89.9191 for the radius of surface 10, in tables 1 and 5. It is -86.9191: only
  then do the printed focal lengths of the parts follow (surfaces 8 to 14: 53.1000, the whole second
  group: 24.9909; as printed they would be 52.416 and 24.868), and with them the focal lengths and
  image distances of the lens.
- Table 5 of the patent prints the same lens again (embodiment 5 there), focused by moving a part of
  its second group.
- The table was read by an AI from the text of the patent and traced before it was taken.
