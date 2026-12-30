# Zoom lens, 11 elements, 29 to 106.11 mm, f/4.6 to 5.9

- lens: US6097547A/master-lens-2
- source: US6097547A
- example: Master lens ML 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 106.11
- f_number: 4.6 to 5.9
- half_field_deg: 36.68 to 11.505
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Front converter lens system using a
diffractive surface". It has 11 elements and 1 aspheric surface. The focal length is 29 to 106.11 mm
at f/4.6 to 5.9, with a half field of 36.68 to 11.505 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 4.6 | 36.68 | 12.5 | 36.894 | 2.8 | 16.887 | 38.86 |
| 2 | 55.5 | 5.2 | 21.265 | 5 | 13.364 | 6.768 | 9.657 | 58.08 |
| 3 | 106.11 | 5.9 | 11.505 | 1.3 | 1.465 | 12.241 | 1.8 | 89.48 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.742 | 2.2 | 1.7432 / 49.34 | element 1 |
| 2 | 27.082 | 7 | air |  |
| 3 | -435.775 | 1.9 | 1.757 / 47.82 | element 2 |
| 4 | 48.328 | 0.15 | air |  |
| 5 | 36.75 | 4.5 | 1.84666 / 23.78 | element 3 |
| 6 | 131.817 | d6 | air |  |
| 7 | 62.216 | 2 | 1.48749 / 70.23 | element 4 |
| 8 | 44.146 | d8 | air |  |
| 9 | 45.529 | 1.5 | 1.84666 / 23.78 | element 5 |
| 10 | 21.55 | 6.5 | 1.713 / 53.87 | element 6 |
| 11 | -97.309 | 0.15 | air |  |
| 12 | 25.213 | 4.85 | 1.48749 / 70.23 | element 7 |
| 13 | infinity | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | -95.677 | 3.5 | 1.80518 / 25.42 | element 8 |
| 16 | -17.366 | 1.4 | 1.762 / 40.1 | element 9 |
| 17 | 39.848 | d17 | air |  |
| 18 | 88.516 | 4 | 1.53996 / 59.45 | element 10 |
| 19 | -39.402 | 0.15 | air | asphere |
| 20 | -97.542 | 1.6 | 1.80518 / 25.42 | element 11 |
| 21 | 215.6 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | 0 | 1.867E-05 | 9.9813E-09 | 5.8878E-10 | -3.5096E-12 | 1.5481E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Master lens ML 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.86 | mm | 0.03 | printed | Master lens ML 2 in text.md |
| f_2 | focal length | position 2 | 55.5 | mm | 0.222 | printed | Master lens ML 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 58.08 | mm | 0.03 | printed | Master lens ML 2 in text.md |
| f_3 | focal length | position 3 | 106.11 | mm | 0.424 | printed | Master lens ML 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 89.48 | mm | 0.03 | printed | Master lens ML 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The zoom lens on which the converters of this patent are screwed.
- Radius 11 is printed as 97.30900. It is taken as -97.309: only so do all three focal lengths and
  back focal distances follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
