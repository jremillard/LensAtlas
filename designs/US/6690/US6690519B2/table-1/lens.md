# Zoom lens, 16 elements, 29 to 290 mm, f/3.4 to 6.2

- lens: US6690519B2/table-1
- source: US6690519B2
- example: Embodiment 1 (Table 1) in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 290
- f_number: 3.4 to 6.2
- half_field_deg: 38 to 4.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "High-magnification zoom lens system". It has 16
elements and 3 aspheric surfaces. The focal length is 29 to 290 mm at f/3.4 to 6.2, with a half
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

| position | focal length | F-number | half field (deg) | d6 | d15 | d21 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.4 | 38 | 1.97 | 26.81 | 3.88 | 8.7 | 38.65 |
| 2 | 75 | 5.1 | 15.5 | 26.23 | 14.11 | 5.41 | 3.06 | 70.21 |
| 3 | 290 | 6.2 | 4.1 | 68.75 | 1.96 | 5.89 | 0.9 | 90.52 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.146 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 79.406 | 0.2 | air |  |
| 3 | 76.212 | 8.07 | 1.497 / 81.6 | element 2 |
| 4 | -806.955 | 0.2 | air |  |
| 5 | 79.792 | 4.78 | 1.72916 / 54.7 | element 3 |
| 6 | 190.48 | d6 | air |  |
| 7 | 69.58 | 0.1 | 1.527 / 43.7 | element 4, asphere |
| 8 | 62.656 | 1 | 1.83481 / 42.7 | element 5 |
| 9 | 18.234 | 7.2 | air |  |
| 10 | -40.346 | 0.9 | 1.7725 / 49.6 | element 6 |
| 11 | 67.752 | 0.1 | air |  |
| 12 | 35.338 | 5.25 | 1.84666 / 23.8 | element 7 |
| 13 | -45.036 | 1.23 | air |  |
| 14 | -26.795 | 0.9 | 1.816 / 46.6 | element 8 |
| 15 | 9255.889 | d15 | air |  |
| 16 | infinity | 1.1 | air | stop |
| 17 | 23.562 | 5.41 | 1.618 / 63.4 | element 9 |
| 18 | -71.781 | 0.99 | air |  |
| 19 | 39.03 | 4.5 | 1.58636 / 60.9 | element 10, asphere |
| 20 | -31.856 | 0.9 | 1.84666 / 23.8 | element 11 |
| 21 | 142.435 | d21 | air |  |
| 22 | -46.02 | 2.46 | 1.80518 / 25.4 | element 12 |
| 23 | -21.747 | 0.8 | 1.804 / 46.6 | element 13 |
| 24 | -170.299 | d24 | air |  |
| 25 | 30.655 | 4.77 | 1.53172 / 48.9 | element 14 |
| 26 | -30.655 | 1.83 | air |  |
| 27 | -46.552 | 0.4 | 1.527 / 43.7 | element 15, asphere |
| 28 | -28.95 | 0.9 | 1.83481 / 42.7 | element 16 |
| 29 | 88.873 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.7479E-06 | -1.2214E-08 | 3.2474E-11 | -7.0083E-14 |
| 19 | 0 | -8.6221E-06 | -1.1082E-08 | -6.6653E-11 | -2.1364E-13 |
| 27 | 0 | -4.7686E-05 | -8.5624E-08 | 2.8035E-10 | -3.1648E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1 (Table 1) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.65 | mm | 0.12 | printed | Embodiment 1 (Table 1) in text.md |
| f_2 | focal length | position 2 | 75 | mm | 0.3 | printed | Embodiment 1 (Table 1) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 70.21 | mm | 0.12 | printed | Embodiment 1 (Table 1) in text.md |
| f_3 | focal length | position 3 | 290 | mm | 1.16 | printed | Embodiment 1 (Table 1) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 90.52 | mm | 0.12 | printed | Embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient A8 of surface 7 is printed as -0.32474e-10. It is taken as positive, as in all
  other embodiments: only so are the pictures sharp at 290 mm (all light from the middle within
  0.007 mm instead of 0.042 mm) and at 75 mm.
- Radius 5 is printed as -79.792. It is taken as 79.792 (Embodiment 2 has 82.558): only so do the
  focal lengths follow, within 0.1 %.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.007 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
