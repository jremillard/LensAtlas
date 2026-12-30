# Zoom lens, 4 elements, 24.7 to 46.56 mm, f/4.65 to 6.91

- lens: US5602676A/table-2
- source: US5602676A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 46.56
- f_number: 4.65 to 6.91
- half_field_deg: 34.4 to 20.4
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens of only four lenses by Kodak for a 35 mm compact camera, 24.7 to 46.56 mm. A
positive front group stands before a negative rear group. The front lens is a weak negative lens
with two aspheric faces, made so that small errors in centering do not tilt the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.65 | 34.4 | 6.775 | 7.47 |
| 2 | 33.87 | 5.5 | 26.8 | 4.112 | 16.23 |
| 3 | 46.56 | 6.91 | 20.4 | 2.155 | 28.36 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 1.85 | 1.844 / 23.8 | element 1, asphere |
| 2 | 31.12056 | 3.042 | air | asphere |
| 3 | 35.279 | 3.025 | 1.603 / 60.6 | element 2 |
| 4 | -9.1885 | 1.25 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -36.80015 | 2.945 | 1.492 / 54.7 | element 3, asphere |
| 7 | -14.2014 | 2.317 | air |  |
| 8 | -6.7662 | 1.648 | 1.788 / 47.5 | element 4 |
| 9 | -31.922 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -3.436E-04 | 5.803E-06 | -2.857E-07 | 3.927E-09 |
| 2 | 0 | -2.2979E-05 | 1.4654E-05 | -4.4366E-07 | 1.1411E-08 |
| 6 | -31.5475 | 1.9555E-04 | 9.5923E-07 | 1.136E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.21 | printed | TABLE 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.47 | mm | 0.16 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 33.87 | mm | 0.21 | printed | TABLE 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 16.23 | mm | 0.16 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 46.56 | mm | 0.21 | printed | TABLE 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 28.36 | mm | 0.16 | printed | TABLE 2 in text.md |
| f1 | focal length of the front group | e line | 15.947 | mm | 0.096 | printed | TABLE 2 |
| f2 | focal length of the rear group | e line | -15.248 | mm | 0.107 | printed | TABLE 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed by their curvature C; the radius here is 1/C. The indices have
  three decimals and are for the green e line, so the calculated values can be off by up to 0.5 %.
- The table gives no index and no Abbe number for the first lens. Table 3 gives 1.844 and 23.8 for
  the first lens of the third embodiment. With these numbers all focal lengths, image distances and
  the focal lengths of both groups of this embodiment agree with the printed ones to 0.5 %, so they
  are used here.
- F-numbers of the two ends as told in the text; the middle one from the printed diameter of the
  entrance pupil (6.16 mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
