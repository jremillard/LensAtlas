# Zoom lens, 4 elements, 28.97 to 77.49 mm, f/6.8 to 9.3

- lens: US5602676A/table-1
- source: US5602676A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.97 to 77.49
- f_number: 6.8 to 9.3
- half_field_deg: 36.6 to 15.6
- wavelength_um: 0.5461
- reading: AI

## Description

A small zoom lens of only four lenses by Kodak for a 35 mm compact camera, 28.97 to 77.49 mm. A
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
| 1 | 28.97 | 6.8 | 36.6 | 10.567 | 7.99 |
| 2 | 47.47 | 7.9 | 24.3 | 5.048 | 25.63 |
| 3 | 77.49 | 9.3 | 15.6 | 1.7 | 54.27 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.617 | 1.66 | 1.844 / 23.8 | element 1, asphere |
| 2 | -36.42629 | 1.736 | air | asphere |
| 3 | 66.447 | 5.892 | 1.552 / 63.5 | element 2 |
| 4 | -10.541 | 1.327 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -73.47485 | 3.517 | 1.59 / 30.9 | element 3, asphere |
| 7 | -17.21929 | 2.412 | air | asphere |
| 8 | -8.995 | 1.254 | 1.804 / 39.6 | element 4 |
| 9 | -99.5818 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.1415E-04 | 1.0454E-05 | -3.043E-07 | 4.2687E-09 |
| 2 | 0 | -4.4582E-05 | 1.1987E-05 | -3.0619E-07 | 5.166E-09 |
| 6 | 0 | 1.9217E-05 | 3.1493E-07 | 7.2253E-09 | -1.6193E-10 |
| 7 | 3.0955 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.97 | mm | 0.21 | printed | TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.99 | mm | 0.16 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 47.47 | mm | 0.21 | printed | TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.63 | mm | 0.16 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 77.49 | mm | 0.21 | printed | TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 54.27 | mm | 0.16 | printed | TABLE 1 in text.md |
| f1 | focal length of the front group | e line | 20.74 | mm | 0.124 | printed | TABLE 1 |
| f2 | focal length of the rear group | e line | -19.78 | mm | 0.138 | printed | TABLE 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric surfaces are printed by their curvature C; the radius here is 1/C. The indices have
  three decimals and are for the green e line, so the calculated values can be off by up to 0.5 %.
- The table gives no index and no Abbe number for the first lens. Table 3 gives 1.844 and 23.8 for
  the first lens of the third embodiment. With these numbers all focal lengths, image distances and
  the focal lengths of both groups of this embodiment agree with the printed ones to 0.5 %, so they
  are used here. Table 1 of US5642231A, the same lens, prints them too.
- The table was read by an AI from the text of the patent and traced before it was taken.
