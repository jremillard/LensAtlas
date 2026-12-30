# Zoom lens, 17 elements, 29 to 77.6 mm, f/2.9

- lens: US5930051A/embodiment-6
- source: US5930051A
- example: Embodiment 6, TABLE 6 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 29 to 77.6
- f_number: 2.9
- half_field_deg: 38 to 15.2
- magnification: 0 to -0.1919
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system for inner focusing". It has 17
elements and 2 aspheric surfaces. The focal length is 29 to 77.6 mm at f/2.9, with a half field of
38 to 15.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d5 | d13 | d19 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | infinity | 2.9 | 38 | 1.21871 | 19.06664 | 13.40077 | 38.6443 |
| 2 | 50 | infinity | 2.9 | not given | 21.36961 | 6.7302 | 3.52987 | 61.26511 |
| 3 | 77.6 | infinity | 2.9 | 15.2 | 42.8006 | 1.31137 | 5.45856 | 75.70795 |
| 4 | 28.263 | 819.5456 | not given | not given | 1.21871 | 19.91209 | 12.55532 | 38.6443 |
| 5 | 48.666 | 1413.457 | not given | not given | 21.36961 | 7.35645 | 2.90362 | 61.26511 |
| 6 | 75.134 | 2179.911 | not given | not given | 42.8006 | 1.95021 | 4.81972 | 75.70795 |
| 7 | 27.252 | 309.2491 | not given | not given | 1.21871 | 21.13044 | 11.33697 | 38.6443 |
| 8 | 44.988 | 288.6848 | not given | not given | 21.36961 | 9.24417 | 1.0159 | 61.26511 |
| 9 | 65.033 | 256.301 | not given | not given | 42.8006 | 4.99474 | 1.77519 | 75.70795 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4424.2361 | 2 | 1.860741 / 23.01 | element 1 |
| 2 | 263.3742 | 6.5 | 1.49782 / 82.52 | element 2 |
| 3 | -276.9713 | 0.1 | air |  |
| 4 | 63.8212 | 7.5 | 1.651599 / 58.5 | element 3 |
| 5 | 153.6678 | d5 | air |  |
| 6 | 106.213 | 1.7 | 1.772789 / 49.45 | element 4 |
| 7 | 16.7681 | 14.2656 | air | asphere |
| 8 | 48.6782 | 9 | 1.69911 / 27.83 | element 5 |
| 9 | -22.4975 | 1.7 | 1.772789 / 49.45 | element 6 |
| 10 | -155.8207 | 2.8 | air |  |
| 11 | -38.5912 | 1.7 | 1.796681 / 45.37 | element 7, asphere |
| 12 | 54.6263 | 5.5 | 1.51823 / 58.9 | element 8 |
| 13 | -140.4089 | d13 | air |  |
| 14 | infinity | 2.5 | air | stop |
| 15 | 271.7899 | 7 | 1.51823 / 58.9 | element 9 |
| 16 | -47.51 | 0.1 | air |  |
| 17 | 69.4841 | 11 | 1.51823 / 58.9 | element 10 |
| 18 | -35.5935 | 2 | 1.860741 / 23.01 | element 11 |
| 19 | -93.3151 | d19 | air |  |
| 20 | 47.6503 | 5.3 | 1.51823 / 58.9 | element 12 |
| 21 | 94.9464 | 11.7812 | air |  |
| 22 | 136.0334 | 3.5 | 1.5168 / 64.1 | element 13 |
| 23 | -211.0196 | 1.6 | 1.796681 / 45.37 | element 14 |
| 24 | 69.1637 | 3.6737 | air |  |
| 25 | 1875.5725 | 6 | 1.651599 / 58.5 | element 15 |
| 26 | -43.3126 | 0.2 | air |  |
| 27 | 73.3868 | 5 | 1.5168 / 64.1 | element 16 |
| 28 | -231.8568 | 4 | air |  |
| 29 | -36.2115 | 2 | 1.840421 / 43.35 | element 17 |
| 30 | -90.3805 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.248 | -3.5332E-06 | -1.1175E-08 | 5.114E-12 | -1.0452E-13 |
| 11 | 0.528 | 7.852E-06 | 7.4448E-09 | 7.8505E-12 | -2.5023E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.6443 | mm | 0.174 | printed | Embodiment 6, TABLE 6 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 61.26511 | mm | 0.3 | printed | Embodiment 6, TABLE 6 in text.md |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 75.70795 | mm | 0.4656 | printed | Embodiment 6, TABLE 6 in text.md |
| m_4 | magnification | position 4 | -0.03333 |  | 0.0002 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_4 | paraxial image distance from the last surface | position 4 | 38.6443 | mm | 0.174 | printed | Embodiment 6, TABLE 6 in text.md |
| m_5 | magnification | position 5 | -0.03333 |  | 0.0002 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_5 | paraxial image distance from the last surface | position 5 | 61.26511 | mm | 0.3 | printed | Embodiment 6, TABLE 6 in text.md |
| m_6 | magnification | position 6 | -0.03333 |  | 0.0002 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_6 | paraxial image distance from the last surface | position 6 | 75.70795 | mm | 0.4656 | printed | Embodiment 6, TABLE 6 in text.md |
| m_7 | magnification | position 7 | -0.08061 |  | 0.00032 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_7 | paraxial image distance from the last surface | position 7 | 38.6443 | mm | 0.174 | printed | Embodiment 6, TABLE 6 in text.md |
| m_8 | magnification | position 8 | -0.13325 |  | 0.00053 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_8 | paraxial image distance from the last surface | position 8 | 61.26511 | mm | 0.3 | printed | Embodiment 6, TABLE 6 in text.md |
| m_9 | magnification | position 9 | -0.19189 |  | 0.00077 | printed | Embodiment 6, TABLE 6 in text.md |
| bf_9 | paraxial image distance from the last surface | position 9 | 75.70795 | mm | 0.4656 | printed | Embodiment 6, TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** d13 of position 6 is printed as 1.85021. Used here: 1.95021. d13 and d19
  then add up to 6.76993 as at positions 3 and 9, and the printed magnification and image distance
  follow.
- Positions 4 to 9 are focused on near objects by moving the third lens group. The object distances
  and spaces are printed, the focal lengths are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
