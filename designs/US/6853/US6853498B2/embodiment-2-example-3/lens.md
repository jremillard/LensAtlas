# Zoom lens for a digital camera, 4-11.57 mm, embodiment 2, example 3

- lens: US6853498B2/embodiment-2-example-3
- source: US6853498B2
- example: Embodiment 2, example 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 11.57
- f_number: 2.86 to 4.87
- half_field_deg: 30.36 to 11.07
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Zoom lens". It has 6 elements and 4
aspheric surfaces. The focal length is 4 to 11.57 mm at f/2.86 to 4.87, with a half field of 30.36
to 11.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 2.86 | 30.36 | 13.041 | 3.81 | 1.691 | 0.999683 |
| 2 | 7.74 | 3.83 | 16.425 | 4.402 | 7.631 | 1.873 | 0.999683 |
| 3 | 11.57 | 4.87 | 11.07 | 1.522 | 11.994 | 1.682 | 0.999683 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.3 | 1 | 1.8061 / 40.74 | element 1, asphere |
| 2 | 5.065 | 1.09 | air | asphere |
| 3 | 7.452 | 1.85 | 1.8052 / 25.45 | element 2 |
| 4 | 74.484 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 3.985 | 1.97 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -9.388 | 0.1 | air | asphere |
| 8 | 7.333 | 0.5 | 1.8467 / 23.78 | element 4 |
| 9 | 2.8 | d9 | air |  |
| 10 | 17.311 | 1.36 | 1.5168 / 64.2 | element 5 |
| 11 | -17.526 | d11 | air |  |
| 12 | infinity | 2 | 1.5168 / 64.2 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.73617E-03 | -1.26193E-04 | 2.39511E-06 | -4.22503E-10 |
| 2 | -0.279487 | 2.26345E-03 | 1.84699E-05 | -1.59298E-05 | 6.42625E-07 |
| 6 | -2.1111 | 1.23815E-03 | -3.04806E-04 | 9.3542E-06 | -6.86632E-06 |
| 7 | 5.15134 | 8.08235E-04 | -2.20064E-04 | -2.92824E-05 | 2.51232E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.016 | printed | Embodiment 2, example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.999683 | mm | 0.05 | printed | Embodiment 2, example 3 in text.md |
| f_2 | focal length | position 2 | 7.74 | mm | 0.031 | printed | Embodiment 2, example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.999683 | mm | 0.05 | printed | Embodiment 2, example 3 in text.md |
| f_3 | focal length | position 3 | 11.57 | mm | 0.0463 | printed | Embodiment 2, example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.999683 | mm | 0.05 | printed | Embodiment 2, example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
