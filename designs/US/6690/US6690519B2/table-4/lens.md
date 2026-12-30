# Zoom lens, 18 elements, 29 to 290.01 mm, f/3.4 to 6.2

- lens: US6690519B2/table-4
- source: US6690519B2
- example: Embodiment 4 (Table 4) in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290.01
- f_number: 3.4 to 6.2
- half_field_deg: 38 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 18
elements and 2 aspheric surfaces. The focal length is 29 to 290.01 mm at f/3.4 to 6.2, with a half
field of 38 to 4.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 | d23 | d26 | d33 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.4 | 38 | 2.13 | 28.56 | 3.08 | 8.99 | 38.8 |
| 2 | 85.01 | 5.2 | 13.8 | 33.07 | 14.03 | 4.23 | 2.66 | 72.42 |
| 3 | 290.01 | 6.2 | 4.1 | 69.57 | 2.09 | 4.46 | 1.1 | 91.53 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.838 | 1.85 | 1.80518 / 25.4 | element 1 |
| 2 | 63.737 | 0.65 | air |  |
| 3 | 65.276 | 7.53 | 1.497 / 81.6 | element 2 |
| 4 | 284.82 | 0.2 | air |  |
| 5 | 76.237 | 6.83 | 1.60311 / 60.7 | element 3 |
| 6 | 537.185 | d6 | air |  |
| 7 | 289.3 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 153 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 19.429 | 6.55 | air |  |
| 10 | -48.068 | 0.9 | 1.804 / 46.6 | element 6 |
| 11 | 81.414 | 0.24 | air |  |
| 12 | 39.545 | 5.43 | 1.84666 / 23.8 | element 7 |
| 13 | -39.545 | 1.18 | air |  |
| 14 | -25.736 | 0.9 | 1.816 / 46.6 | element 8 |
| 15 | -277.688 | d15 | air |  |
| 16 | infinity | 0.7 | air | stop |
| 17 | 23.932 | 5.3 | 1.497 / 81.6 | element 9 |
| 18 | -98.408 | 0.1 | air |  |
| 19 | 54.826 | 2.69 | 1.713 / 53.9 | element 10 |
| 20 | -298.996 | 0.1 | air |  |
| 21 | 35.144 | 4.86 | 1.48749 / 70.2 | element 11 |
| 22 | -35.144 | 0.9 | 1.80518 / 25.4 | element 12 |
| 23 | 80.938 | d23 | air |  |
| 24 | -31.703 | 2.7 | 1.80518 / 25.4 | element 13 |
| 25 | -17.896 | 0.9 | 1.804 / 46.6 | element 14 |
| 26 | -96.812 | d26 | air |  |
| 27 | 36.657 | 2.9 | 1.48749 / 70.2 | element 15 |
| 28 | -371.449 | 0.1 | air |  |
| 29 | 84.167 | 2.95 | 1.58144 / 40.7 | element 16 |
| 30 | -48.824 | 0.77 | air |  |
| 31 | -92.951 | 0.4 | 1.527 / 43.7 | element 17, asphere |
| 32 | -42.595 | 0.9 | 1.83481 / 42.7 | element 18 |
| 33 | 52.699 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 5.4748E-06 | -3.7507E-09 | 2.2344E-12 | 7.6798E-14 |
| 31 | 0 | -4.4553E-05 | 5.0534E-09 | -6.2677E-10 | 3.154E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 4 (Table 4) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.8 | mm | 0.12 | printed | Embodiment 4 (Table 4) in text.md |
| f_2 | focal length | position 2 | 85.01 | mm | 0.34 | printed | Embodiment 4 (Table 4) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 72.42 | mm | 0.12 | printed | Embodiment 4 (Table 4) in text.md |
| f_3 | focal length | position 3 | 290.01 | mm | 1.16 | printed | Embodiment 4 (Table 4) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 91.53 | mm | 0.12 | printed | Embodiment 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Thickness 17 is printed as 1.10. It is taken as 0.10, the same as the two other thin air spaces of
  this group: then all focal lengths and back focal lengths follow within 0.08 %, instead of 0.4 mm
  off.
- The Abbe number of the thin plastic layers (surfaces 7 and 30) is printed as 0.0. It is taken as
  43.7, the value that the other embodiments print for the same index.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.01 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
