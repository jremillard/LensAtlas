# Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.6

- lens: US5638216A/example-23
- source: US5638216A
- example: Example 23 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.9
- f_number: 1.6 to 2.6
- half_field_deg: 29.55 to 3.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 1 to 9.9 mm at f/1.6 to 2.6, with a half field of 29.55 to 3.25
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 29.55 | 0.16 | 3.5 | 1.28 | 1.59 | 0.2005456 |
| 2 | 3.28 | not given | not given | 2.21 | 1.45 | 0.54 | 2.33 | 0.2016859 |
| 3 | 9.9 | 2.6 | 3.25 | 3.42 | 0.25 | 1.28 | 1.59 | 0.1846197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.0539 | 0.2301 | 1.80518 / 25.4 | element 1 |
| 2 | 4.2474 | 0.9558 | 1.60311 / 60.7 | element 2 |
| 3 | -23.009 | 0.0354 | air |  |
| 4 | 3.2644 | 0.4602 | 1.6935 / 53.2 | element 3 |
| 5 | 6.2931 | d5 | air |  |
| 6 | 4.2876 | 0.1239 | 1.883 / 40.8 | element 4 |
| 7 | 1.1941 | 0.5301 | air |  |
| 8 | -1.9465 | 0.1239 | 1.6968 / 55.5 | element 5 |
| 9 | 1.9767 | 0.1947 | air |  |
| 10 | 2.6439 | 0.3009 | 1.84666 / 23.8 | element 6 |
| 11 | -25.115 | d11 | air |  |
| 12 | infinity | 0.1947 | air | stop |
| 13 | 2.9181 | 0.5664 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -6.6244 | d14 | air |  |
| 15 | 3.6972 | 0.1062 | 1.84666 / 23.8 | element 8 |
| 16 | 1.5624 | 0.6903 | 1.51633 / 64.2 | element 9 |
| 17 | -4.7589 | 0.0265 | air |  |
| 18 | -1096.8046 | 0.2124 | 1.60311 / 60.7 | element 10 |
| 19 | -5.4821 | d19 | air |  |
| 20 | infinity | 0.885 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 2.5389 | -3.0087E-02 | -7.6167E-04 | -3.0263E-03 | 1.9403E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.00402 | printed | Example 23 in text.md |
| f_2 | focal length | position 2 | 3.28 | mm | 0.0132 | printed | Example 23 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.0398 | printed | Example 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is given for a shortest focal length of 1 mm. Real sizes follow by multiplying all
  lengths.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0017 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
