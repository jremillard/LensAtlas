# Zoom lens, 4 elements, 39.33 to 67.55 mm, f/4.7 to 8

- lens: US5805352A/example-4
- source: US5805352A
- example: Example 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.33 to 67.55
- f_number: 4.7 to 8
- half_field_deg: 28.8 to 17.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having two lens units".
It has 4 elements and 3 aspheric surfaces. The focal length is 39.33 to 67.55 mm at f/4.7 to 8, with
a half field of 28.8 to 17.75 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 39.33 | 4.7 | 28.8 | 16.031 | 7.61 |
| 2 | 51.54 | 6.1 | 22.75 | 9.926 | 20.87 |
| 3 | 67.55 | 8 | 17.75 | 5.265 | 38.24 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.516 | 5 | 1.78472 / 25.68 | element 1, asphere |
| 2 | 161.846 | 10 | 1.56873 / 63.16 | element 2 |
| 3 | -14.5758 | 1 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -680.317 | 2.7 | 1.5263 / 51.17 | element 3, asphere |
| 6 | -2733.4919 | 7.9101 | air | asphere |
| 7 | -10.9962 | 1.5 | 1.58904 / 53.2 | element 4 |
| 8 | -25.611 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.9395 | -7.6436E-05 | -1.4614E-07 | -3.1177E-09 | -7.3097E-12 |
| 5 | -4.454 | 2.5352E-05 | 1.1962E-06 | -2.7426E-08 | 1.7817E-10 |
| 6 | 0 | -1.8393E-05 | 8.128E-07 | -2.0663E-08 | 9.9767E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.61 | mm | 0.05 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 20.87 | mm | 0.05 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 38.24 | mm | 0.05 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d stand one line apart from the radii in the text of the patent; they are numbered with
  the radii here.
- The table was read by an AI from the text of the patent and traced before it was taken.
