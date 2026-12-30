# Zoom lens, 8 elements, 39 to 140 mm, f/5.3 to 12.8

- lens: US6421186B2/embodiment-2
- source: US6421186B2
- example: Table 2, Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 140
- f_number: 5.3 to 12.8
- half_field_deg: 28.4 to 8.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 8
elements and 1 aspheric surface. The focal length is 39 to 140 mm at f/5.3 to 12.8, with a half
field of 28.4 to 8.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 39 | 5.3 | 28.4 | 2.58 | 13.23 | 9.14 |
| 2 | 70 | 6.9 | 16.9 | 2.3 | 6.34 | 34.2 |
| 3 | 140 | 12.8 | 8.8 | 2.02 | 1.99 | 90.6 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.518 | 2.3 | 1.55234 / 59.2 | element 1 |
| 2 | -296.557 | 1.03 | air |  |
| 3 | -17.83 | 1.2 | 1.8046 / 33 | element 2 |
| 4 | 19.584 | 2.56 | 1.7287 / 28.2 | element 3 |
| 5 | -68.966 | d5 | air |  |
| 6 | -219.35 | 2.62 | 1.48749 / 70.2 | element 4 |
| 7 | -15.969 | 0.1 | air |  |
| 8 | 111.163 | 3.26 | 1.49877 / 61.6 | element 5 |
| 9 | -11.101 | 1.1 | 1.804 / 46.6 | element 6 |
| 10 | -19.45 | 1 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -42.253 | 2.53 | 1.58547 / 29.9 | element 7, asphere |
| 13 | -22.886 | 4.17 | air |  |
| 14 | -10.292 | 1.4 | 1.69 / 56.2 | element 8 |
| 15 | -86.931 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | 7.141E-05 | 1.977E-07 | 3.589E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Table 2, Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.14 | mm | 0.234 | printed | Table 2, Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Table 2, Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.2 | mm | 0.42 | printed | Table 2, Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | Table 2, Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 90.6 | mm | 0.84 | printed | Table 2, Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last F-number is printed as "128" and taken as 12.8.
- The patent does not count the diaphragm as a surface. It is surface 11 here, so the numbers behind
  it are one higher than in the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
