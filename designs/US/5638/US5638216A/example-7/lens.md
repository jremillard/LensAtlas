# Zoom lens, 12 elements, 1 to 9.51 mm, f/1.4 to 2.3

- lens: US5638216A/example-7
- source: US5638216A
- example: Example 7 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.51
- f_number: 1.4 to 2.3
- half_field_deg: 27.65 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 9.51 mm at f/1.4 to 2.3, with a half field of 27.65 to 3.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.4 | 27.65 | 0.15 | 3.58 | 1.6 | 0.8083989 |
| 2 | 2.3 | not given | not given | 1.74 | 1.99 | 1.14 | 1.263925 |
| 3 | 9.51 | 2.3 | 3.2 | 3.33 | 0.39 | 1.59 | 0.8307916 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8723 | 0.1966 | 1.80518 / 25.4 | element 1 |
| 2 | 3.8593 | 1.0322 | 1.60311 / 60.7 | element 2 |
| 3 | -29.9795 | 0.0328 | air |  |
| 4 | 3.2543 | 0.5079 | 1.51633 / 64.2 | element 3 |
| 5 | 7.0248 | d5 | air |  |
| 6 | 6.1721 | 0.1311 | 1.7725 / 49.6 | element 4 |
| 7 | 1.1967 | 0.5243 | air |  |
| 8 | -2.1406 | 0.1311 | 1.6968 / 55.5 | element 5 |
| 9 | 2.1406 | 0.1966 | air |  |
| 10 | 2.5843 | 0.3277 | 1.84666 / 23.8 | element 6 |
| 11 | 44.425 | d11 | air |  |
| 12 | infinity | 0.3277 | air | stop |
| 13 | 2.9868 | 0.8356 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -3.9633 | 0.0246 | air |  |
| 15 | 12.2877 | 0.3768 | 1.6825 / 44.7 | element 8 |
| 16 | -9.1728 | 0.0492 | air |  |
| 17 | -5.7406 | 0.1311 | 1.834 / 37.2 | element 9 |
| 18 | 5.7406 | d18 | air |  |
| 19 | 3.6597 | 0.1311 | 1.84666 / 23.8 | element 10 |
| 20 | 1.9611 | 0.8028 | 1.48749 / 70.2 | element 11 |
| 21 | -4.2504 | 0.0246 | air |  |
| 22 | 2.7954 | 0.4587 | 1.48749 / 70.2 | element 12 |
| 23 | 71.7608 | 0.983 | air |  |
| 24 | infinity | 0.6553 | 1.51633 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.46134E-02 | -9.43232E-05 | 1.04998E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00475 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 2.3 | mm | 0.0109 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 9.51 | mm | 0.0452 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.00094 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
