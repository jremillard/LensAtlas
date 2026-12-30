# Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14

- lens: US5986821A/embodiment-2
- source: US5986821A
- example: Second embodiment, TABLE 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29 to 77.5
- f_number: 4.17 to 11.14
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries Ltd. from the patent "Two lens group zoom lens system
with a high zooming ratio". It has 7 elements and 1 aspheric surface. The focal length is 29 to 77.5
mm at f/4.17 to 11.14, with a half field of 36 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 |
|---|---|---|---|---|---|
| 1 | 29 | 4.17 | 36 | 10.935 | 8.1515 |
| 2 | 77.5 | 11.14 | not given | 2.1859 | 54.2913 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.57596 | 1.45 | 1.632 / 34.14 | element 1 |
| 2 | 19.13213 | 1.1161 | air |  |
| 3 | -15.9613 | 2.75 | 1.835 / 42.98 | element 2 |
| 4 | 9.19032 | 3.2 | 1.497 / 81.61 | element 3 |
| 5 | -14.82112 | 1.9 | air |  |
| 6 | 24.54854 | 3.2 | 1.5714 / 51.7 | element 4 |
| 7 | -14.09705 | 0.8 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -52.01237 | 2.75 | 1.79062 / 29.51 | element 5 |
| 10 | -14.9059 | 1.7941 | air |  |
| 11 | -11.64993 | 0.8 | 1.85 / 31.29 | element 6, asphere |
| 12 | -26.47213 | 1.4372 | air |  |
| 13 | -14.44162 | 0.8 | 1.835 / 42.98 | element 7 |
| 14 | -189.84079 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.1081161 | 3.532647762897E-05 | -2.919501416924E-07 | 2.930782487008E-09 | -6.681419507414E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Second embodiment, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.1515 | mm | 0.174 | printed | Second embodiment, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 77.5 | mm | 0.31 | printed | Second embodiment, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 54.2913 | mm | 0.465 | printed | Second embodiment, TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
