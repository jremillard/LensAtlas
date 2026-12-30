# Zoom lens, 5 elements, 29 to 68 mm, f/5.6 to 12.5

- lens: US6297914B1/embodiment-1
- source: US6297914B1
- example: Embodiment 1, table 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 68
- f_number: 5.6 to 12.5
- half_field_deg: 35.9 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 2 aspheric surfaces. The focal length is 29 to 68 mm at f/5.6 to 12.5, with a half
field of 35.9 to 17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29 | 5.6 | 35.9 | 7.35 | 10.65 |
| 2 | 45 | 8.5 | 25.7 | 3.86 | 25.93 |
| 3 | 68 | 12.5 | 17.7 | 1.71 | 47.91 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.336 | 2.4 | 1.834 / 37.2 | element 1 |
| 2 | 168.933 | 1.85 | air |  |
| 3 | 20.291 | 2.6 | 1.58547 / 29.9 | element 2, asphere |
| 4 | 16.179 | 1 | air |  |
| 5 | 17.272 | 4.2 | 1.48749 / 70.2 | element 3 |
| 6 | -8.718 | 0.75 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -31.238 | 2.6 | 1.58547 / 29.9 | element 4, asphere |
| 9 | -15.576 | 3.01 | air |  |
| 10 | -7.503 | 1.4 | 1.7725 / 49.6 | element 5 |
| 11 | -41.346 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.614E-04 | -4.543E-06 | -1.363E-07 |
| 8 | 0 | 1.437E-04 | 2.196E-07 | 3.855E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1, table 1, in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 10.65 | mm | 0.174 | printed | Embodiment 1, table 1, in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Embodiment 1, table 1, in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.93 | mm | 0.27 | printed | Embodiment 1, table 1, in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | Embodiment 1, table 1, in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 47.91 | mm | 0.408 | printed | Embodiment 1, table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
