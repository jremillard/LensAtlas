# Zoom lens, 11 elements, 0.94246 to 1.73881 mm, f/4.09

- lens: US5831773A/embodiment-4
- source: US5831773A
- example: TABLE 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 9
- object: finite
- focal_length_mm: 0.94246 to 1.73881
- f_number: 4.09
- half_field_deg: 53.4 to 36.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 0.94246 to 1.73881 mm at f/4.09, with a half field of 53.4 to 36.85
degrees. The table gives 9 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d7 | d20 |
|---|---|---|---|---|---|---|
| 1 | 1 | infinity | 4.09 | 53.4 | 1.9838 | 2.39241 |
| 2 | 1.49254 | infinity | 4.09 | not given | 0.51143 | 3.04979 |
| 3 | 1.73881 | infinity | 4.09 | 36.85 | 0.08804 | 3.37849 |
| 4 | 0.98161 | 37.914 | not given | not given | 2.06737 | 2.392621 |
| 5 | 1.465 | 57.6155 | not given | not given | 0.56742 | 3.049886 |
| 6 | 1.7067 | 67.4663 | not given | not given | 0.1361 | 3.378502 |
| 7 | 0.94246 | 10.1866 | not given | not given | 2.25619 | 2.395185 |
| 8 | 1.3678 | 10.1866 | not given | not given | 0.78382 | 3.055923 |
| 9 | 1.5719 | 10.1866 | not given | not given | 0.36043 | 3.386794 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6362 | 0.1269 | 1.79631 / 40.9 | element 1 |
| 2 | 0.9406 | 1.0448 | air | asphere |
| 3 | 228.8063 | 0.1194 | 1.796681 / 45.37 | element 2 |
| 4 | 1.4223 | 0.3507 | 1.51823 / 58.9 | element 3 |
| 5 | 3.0941 | 0.0086 | air |  |
| 6 | 2.1203 | 0.3955 | 1.804581 / 25.5 | element 4 |
| 7 | -28.7191 | d7 | air |  |
| 8 | 1.6899 | 0.2612 | 1.51823 / 58.9 | element 5 |
| 9 | -7.1217 | 0.0075 | air |  |
| 10 | 2.3294 | 0.2239 | 1.51823 / 58.9 | element 6 |
| 11 | 17.6869 | 0.1119 | air |  |
| 12 | infinity | 0.1119 | air | stop |
| 13 | -4.9166 | 0.5224 | 1.51823 / 58.9 | element 7 |
| 14 | -0.8785 | 0.2239 | 1.79631 / 40.9 | element 8 |
| 15 | 13.0412 | 0.0522 | air |  |
| 16 | -6.8986 | 0.1493 | 1.80384 / 33.89 | element 9 |
| 17 | 1.4222 | 0.3433 | 1.48749 / 70.41 | element 10 |
| 18 | -1.418 | 0.0075 | air |  |
| 19 | 23.6471 | 0.209 | 1.5168 / 64.1 | element 11 |
| 20 | -1.655 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.9102 | 2.9749E-02 | 3.0909E-03 | 8.4986E-03 | -1.5111E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | TABLE 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 2.39241 | mm | 0.004 | printed | TABLE 5 in text.md |
| f_2 | focal length | position 2 | 1.49254 | mm | 0.00597 | printed | TABLE 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 3.04979 | mm | 0.004 | printed | TABLE 5 in text.md |
| f_3 | focal length | position 3 | 1.73881 | mm | 0.00696 | printed | TABLE 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 3.37849 | mm | 0.004 | printed | TABLE 5 in text.md |
| image_4 | image distance from the last surface | position 4 | 2.39266 | mm | 0.003 | printed | TABLE 5 in text.md |
| image_5 | image distance from the last surface | position 5 | 3.05005 | mm | 0.003 | printed | TABLE 5 in text.md |
| image_6 | image distance from the last surface | position 6 | 3.37875 | mm | 0.003 | printed | TABLE 5 in text.md |
| image_7 | image distance from the last surface | position 7 | 2.39522 | mm | 0.003 | printed | TABLE 5 in text.md |
| image_8 | image distance from the last surface | position 8 | 3.05607 | mm | 0.003 | printed | TABLE 5 in text.md |
| image_9 | image distance from the last surface | position 9 | 3.38701 | mm | 0.003 | printed | TABLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for the focal length 1 (at the wide end). They are kept here, read as
  mm.
- The printed magnifications of the near positions (-0.025, -0.025, -0.025, -0.08148, -0.12162,
  -0.14168) are 1 to 6 percent smaller than those of the trace; the printed image distances agree
  with the trace.
- A flare stop that moves by itself is -0.01492, 0.33582 and 0.48508 behind surface 20 at the three
  focal lengths. It has no row here.
- The table was read by an AI from the text of the patent and traced before it was taken.
