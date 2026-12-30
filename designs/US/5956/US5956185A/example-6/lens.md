# Zoom lens, 11 elements, 39.146 to 86.952 mm, f/2.9 to 5.78

- lens: US5956185A/example-6
- source: US5956185A
- example: Sixth example, TABLE 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.146 to 86.952
- f_number: 2.9 to 5.78
- half_field_deg: 29.18 to 13.82
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 11 elements and 1 aspheric surface. The focal length is 39.146 to 86.952 mm at f/2.9 to 5.78,
with a half field of 29.18 to 13.82 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 39.146 | 2.9 | 29.18 | 1.007 | 15.141 | 7.794 |
| 2 | 86.952 | 5.78 | 13.82 | 15.019 | 1 | 52.082 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.54 | 1.82 | 1.7552 / 27.53 | element 1 |
| 2 | -42.5 | 0.1 | air |  |
| 3 | 1140.3 | 2.06 | 1.497 / 81.6 | element 2 |
| 4 | -30.48 | d4 | air |  |
| 5 | infinity | 3.87 | air | stop |
| 6 | -34.954 | 0.8 | 1.6228 / 56.91 | element 3 |
| 7 | 10 | 4.58 | 1.81474 / 37.03 | element 4 |
| 8 | 106.232 | 1.72 | air | asphere |
| 9 | -31.538 | 3.91 | 1.69895 / 30.05 | element 5 |
| 10 | -91.1 | 0.15 | air |  |
| 11 | 469.1 | 2.87 | 1.6968 / 55.46 | element 6 |
| 12 | -27.39 | 0.12 | air |  |
| 13 | -331.57 | 5.14 | 1.497 / 81.61 | element 7 |
| 14 | -11.925 | 1.08 | 1.84666 / 23.78 | element 8 |
| 15 | -17.888 | d15 | air |  |
| 16 | -1215 | 2.64 | 1.84666 / 23.78 | element 9 |
| 17 | -45 | 0.47 | air |  |
| 18 | -199.67 | 1.4 | 1.8042 / 46.5 | element 10 |
| 19 | 42.797 | 6.62 | air |  |
| 20 | -19.423 | 1.5 | 1.8042 / 46.5 | element 11 |
| 21 | -51.006 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 1.03482375 | 5.413655229E-05 | 7.125278172E-08 | 2.13321541E-09 | -8.454640613E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.146 | mm | 0.157 | printed | Sixth example, TABLE 11 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.794 | mm | 0.234876 | printed | Sixth example, TABLE 11 in text.md |
| f_2 | focal length | position 2 | 86.952 | mm | 0.348 | printed | Sixth example, TABLE 11 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 52.082 | mm | 0.521712 | printed | Sixth example, TABLE 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table marks surface 7 as aspheric, the text and table 12 name the eighth surface. The other
  examples have the aspheric surface at the back of the cemented pair, which is surface 8 here.
- The two variable spaces are not in the text of this example. They are calculated from the printed
  focal lengths and back focal lengths. At the longest focal length the second space comes out as
  1.00 mm, as in the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
