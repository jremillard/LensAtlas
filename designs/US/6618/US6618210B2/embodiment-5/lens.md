# Zoom lens, 8 elements, 4.41 to 13.34 mm, f/2.8 to 4.4

- lens: US6618210B2/embodiment-5
- source: US6618210B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.41 to 13.34
- f_number: 2.8 to 4.4
- half_field_deg: 30.7 to 10.7
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.41 | infinity | 2.8 | 30.7 | 16.33165 | 6.24388 | 0.43365 |
| 2 | 8.82 | infinity | 3.5 | 16 | 5.27225 | 1.44528 | 10.54547 |
| 3 | 13.34 | infinity | 4.4 | 10.7 | 2.40113 | 2.657 | 17.284 |
| 4 | not given | 100 | not given | not given | 16.33165 | 5.8025 | 0.87502 |
| 5 | not given | 100 | not given | not given | 5.27225 | 0.5895 | 11.40125 |
| 6 | not given | 100 | not given | not given | 2.40113 | 0.90003 | 19.04098 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2304 | 2.2545 | 1.77250 / 49.60 | element 1 |
| 2 | 4.2365 | 3.6607 | air |  |
| 3 | 40.7014 | 0.6681 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 6.2588 | 1.8543 | air |  |
| 5 | 9.1628 | 1.2803 | 1.84666 / 23.78 | element 3 |
| 6 | 15.0798 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 38.1499 | 0.8998 | 1.65160 / 58.55 | element 4 |
| 9 | -13.1152 | 0.4846 | air |  |
| 10 | 6.2796 | 1.5325 | 1.74100 / 52.64 | element 5 |
| 11 | 26.1871 | 0.8772 | air |  |
| 12 | -25.9894 | 3.0191 | 1.78470 / 26.29 | element 6 |
| 13 | 5.219 | 1.3095 | air |  |
| 14 | -13.0487 | 1.2076 | 1.69350 / 53.21 | element 7 |
| 15 | -6.7316 | d15 | air | asphere |
| 16 | 8.55 | 1.2992 | 1.51633 / 64.14 | element 8 |
| 17 | 22.6042 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 1.36 | 1.54771 / 62.84 | filter or cover plate |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.0697E-03 | 5.2702E-06 | 2.0826E-06 |
| 15 | 0 | -3.9381E-06 | 1.4383E-06 | -1.8644E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.013 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 8.82 | mm | 0.026 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 13.34 | mm | 0.04 | printed | lens table of Embodiment 5 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 5 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 2.0826E-05 for A8 of surface 3. It is 2.0826E-06, about as large as in
  embodiments 3 and 6: with it the rays of a point at the edge of the wide-angle picture meet within
  0.03 mm, as printed most of them do not get through the lens, and at full aperture the axis of the
  longest setting is blurred by 0.18 mm in place of 0.009 mm.
- The patent prints 13.24 in one place and 13.34 in three places for the longest focal length. The
  calculated one is 13.34.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.003 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
