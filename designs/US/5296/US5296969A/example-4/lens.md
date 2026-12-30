# Zoom lens, 12 elements, 6.18 to 46.559 mm, f/1.85 to 2.05

- lens: US5296969A/example-4
- source: US5296969A
- example: Example 4 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.18 to 46.559
- f_number: 1.85 to 2.05
- half_field_deg: 27 to 3.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having a short total
length". It has 12 elements and 3 aspheric surfaces. The focal length is 6.18 to 46.559 mm at f/1.85
to 2.05, with a half field of 27 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.18 | 1.85 | 27 | 0.9 | 17.514 | 4.894 | 3.77 | 1.16952 |
| 2 | 16.963 | 2 | 10.5 | 10.366 | 8.048 | 3.1 | 5.564 | 1.169966 |
| 3 | 46.559 | 2.05 | 3.9 | 17.114 | 1.3 | 7.164 | 1.5 | 1.169582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.932 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 19.6563 | 5.3 | 1.56873 / 63.16 | element 2 |
| 3 | 635.8758 | 0.15 | air |  |
| 4 | 24.3164 | 3.1 | 1.60311 / 60.7 | element 3 |
| 5 | 104.0707 | d5 | air |  |
| 6 | 103.3221 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 7.2598 | 3.3 | air |  |
| 8 | -10.2495 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 10.7539 | 2.05 | 1.84666 / 23.78 | element 6 |
| 10 | 61.4257 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 6.5887 | 4.095 | 1.6779 / 55.33 | element 7, asphere |
| 13 | -40.0436 | 0.15 | air | asphere |
| 14 | 18.0443 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 5.7498 | d15 | air |  |
| 16 | 9.7581 | 2.45 | 1.58913 / 61.18 | element 9, asphere |
| 17 | -42.3847 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 | element 10 |
| 19 | infinity | 4.4 | 1.54771 / 62.83 | element 11 |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.1636 | -2.5362E-04 | -7.995E-06 | -1.7761E-08 | -5.2061E-09 |
| 13 | -42.743 | 2.4136E-06 | -1.0381E-05 | 1.1206E-07 | -2.884E-09 |
| 16 | -0.2332 | -1.471E-04 | 5.8796E-06 | -1.1041E-06 | 3.6142E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.18 | mm | 0.0247 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 16.963 | mm | 0.0679 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 46.559 | mm | 0.186 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric term P of the patent is 1 for a sphere, so K = P - 1.
- Misprint corrected: A_10 of surface 13 is printed as 0.28840 x 10^-8 and taken as negative. With
  it the blur at the short focal length falls from 0.24 to 0.03 mm.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0089 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
