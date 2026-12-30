# Zoom lens, 18 elements, 29 to 102 mm, f/2.9 to 3.6

- lens: US5930051A/embodiment-3
- source: US5930051A
- example: Embodiment 3, TABLE 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 102
- f_number: 2.9 to 3.6
- half_field_deg: 38.1 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system for inner focusing". It has 18
elements and 2 aspheric surfaces. The focal length is 29 to 102 mm at f/2.9 to 3.6, with a half
field of 38.1 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 2.9 | 38.1 | 1.83627 | 22.32971 | 11.31896 | 37.98123 |
| 2 | 50 | not given | not given | 22.72541 | 10.19405 | 3.03864 | 61.16613 |
| 3 | 102 | 3.6 | 11.6 | 53.09288 | 1.34451 | 4.67401 | 88.18752 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.5952 | 2 | 1.804581 / 25.5 | element 1 |
| 2 | 128.3164 | 7.5 | 1.49782 / 82.52 | element 2 |
| 3 | -327.5485 | 0.1 | air |  |
| 4 | 57.1487 | 5.6 | 1.49782 / 82.52 | element 3 |
| 5 | 97.6515 | d5 | air |  |
| 6 | 116.5721 | 1.7 | 1.772789 / 49.45 | element 4 |
| 7 | 15.3058 | 9.5846 | air | asphere |
| 8 | 66.3316 | 7 | 1.74 / 28.19 | element 5 |
| 9 | -21.6039 | 1.4 | 1.772789 / 49.45 | element 6 |
| 10 | -306.6468 | 2.8 | air |  |
| 11 | -28.1291 | 1.4 | 1.772789 / 49.45 | element 7, asphere |
| 12 | 2082.501 | 3 | 1.5168 / 64.1 | element 8 |
| 13 | -44.8556 | d13 | air |  |
| 14 | infinity | 2.5 | air | stop |
| 15 | 260.8368 | 5.5 | 1.51823 / 58.9 | element 9 |
| 16 | -49.6218 | 0.1 | air |  |
| 17 | 62.8903 | 10 | 1.58913 / 61.09 | element 10 |
| 18 | -32.357 | 2 | 1.79504 / 28.56 | element 11 |
| 19 | -117.0664 | d19 | air |  |
| 20 | 57.3096 | 3.8 | 1.51823 / 58.9 | element 12 |
| 21 | 118.3217 | 2 | air |  |
| 22 | 92.3253 | 5 | 1.5168 / 64.1 | element 13 |
| 23 | -98.6964 | 1.6 | 1.796681 / 45.37 | element 14 |
| 24 | 92.8815 | 9.0151 | air |  |
| 25 | 260.8967 | 1.7 | 1.840421 / 43.35 | element 15 |
| 26 | 42.1391 | 10 | 1.51451 / 54.55 | element 16 |
| 27 | -36.849 | 0.1 | air |  |
| 28 | 81.0309 | 5 | 1.5168 / 64.1 | element 17 |
| 29 | -149.2401 | 4 | air |  |
| 30 | -34.9712 | 2 | 1.772789 / 49.45 | element 18 |
| 31 | -84.5986 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.053 | -8.8259E-06 | -2.9058E-08 | 2.4806E-12 | -5.6231E-13 |
| 11 | -0.8889 | 3.9831E-06 | 1.6644E-08 | 2.6586E-11 | 5.5128E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 3, TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.98123 | mm | 0.174 | printed | Embodiment 3, TABLE 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 3, TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 61.16613 | mm | 0.3 | printed | Embodiment 3, TABLE 3 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 3, TABLE 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 88.18752 | mm | 0.612 | printed | Embodiment 3, TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 15 is printed as 1.518530. Used here: 1.518230, the glass with Abbe number
  58.90 in the other tables of the patent; it gives the printed focal lengths and image distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
