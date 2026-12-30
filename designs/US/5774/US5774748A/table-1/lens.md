# Zoom lens, 7 elements, 39 to 102 mm, f/3.9 to 10

- lens: US5774748A/table-1
- source: US5774748A
- example: Tables 1 and 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 39 to 102
- f_number: 3.9 to 10
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens barrel and camera
having such a barret". It has 7 elements and 1 aspheric surface. The focal length is 39 to 102 mm at
f/3.9 to 10, with a half field of 28.4 to 12 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 9, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 39 | 3.9 | 28.4 | 12.56 | 9.46 |
| 2 | 45 | not given | not given | 10.44 | 14.49 |
| 3 | 70 | not given | not given | 5.42 | 35.81 |
| 4 | 95 | not given | not given | 3.05 | 57.08 |
| 5 | 102 | 10 | 12 | 2.59 | 63.09 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.55 | 2.1 | 1.48749 / 70.2 | element 1 |
| 2 | 42.627 | 1.65 | air |  |
| 3 | -15.428 | 1.66 | 1.834 / 37.2 | element 2 |
| 4 | -30.458 | 3.06 | air |  |
| 5 | 631.122 | 2.8 | 1.51633 / 64.1 | element 3 |
| 6 | -16.98 | 0.1 | air |  |
| 7 | 91.952 | 3.42 | 1.53996 / 59.5 | element 4 |
| 8 | -11.244 | 1.6 | 1.804 / 46.6 | element 5 |
| 9 | -23.784 | d9 | air |  |
| 10 | -42.469 | 2.5 | 1.58547 / 29.9 | element 6, asphere |
| 11 | -26.49 | 5.04 | air |  |
| 12 | -10.416 | 1.5 | 1.71299 / 53.9 | element 7 |
| 13 | -48.829 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 5.96223E-05 | 2.52645E-07 | 2.89629E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Tables 1 and 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.46 | mm | 0.12 | printed | Tables 1 and 2 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | Tables 1 and 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 14.49 | mm | 0.12 | printed | Tables 1 and 2 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | Tables 1 and 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 35.81 | mm | 0.12 | printed | Tables 1 and 2 in text.md |
| f_4 | focal length | position 4 | 95 | mm | 0.38 | printed | Tables 1 and 2 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 57.08 | mm | 0.12 | printed | Tables 1 and 2 in text.md |
| f_5 | focal length | position 5 | 102 | mm | 0.408 | printed | Tables 1 and 2 in text.md |
| bf_5 | paraxial focus from the last surface | position 5 | 63.09 | mm | 0.12 | printed | Tables 1 and 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is from US5751498A embodiment 3, the same lens with three of these five
  positions.
- Table 2 prints the total length for five focal lengths. The image distance is that length minus
  the thicknesses.
- The table was read by an AI from the text of the patent and traced before it was taken.
