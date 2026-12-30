# Zoom lens, 6 elements, 24.7 to 48.5 mm, f/5.6 to 7.8

- lens: US6844987B2/example-6
- source: US6844987B2
- example: Example 6 (tables 16 to 18) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 48.5
- f_number: 5.6 to 7.8
- half_field_deg: 41.2 to 24.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Film Co., Ltd. from the patent "Zoom lens system for covering
superwide-angle area". It has 6 elements and 4 aspheric surfaces. The focal length is 24.7 to 48.5
mm at f/5.6 to 7.8, with a half field of 41.2 to 24.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.65 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 24.7 | 5.6 | 41.2 | 7.42 | 6.97 |
| 2 | 34.8 | 6 | 31.87 | 3.45 | 17.44 |
| 3 | 48.5 | 7.8 | 24.3 | 0.69 | 31.69 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15 | 0.9 | 1.72825 / 28.3 | element 1 |
| 2 | 14.617 | 0.15 | air |  |
| 3 | 12.104 | 3 | 1.68893 / 31.1 | element 2, asphere |
| 4 | -15.304 | 3.3 | air | asphere |
| 5 | -187.376 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 17.478 | 3.6 | 1.72342 / 38 | element 4 |
| 7 | -13.473 | d7 | air |  |
| 8 | -62.488 | 3.1 | 1.5247 / 56.2 | element 5, asphere |
| 9 | -22.448 | 4.15 | air | asphere |
| 10 | -9.827 | 1.3 | 1.7725 / 49.6 | element 6 |
| 11 | -121.751 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0.026407 | -2.0858E-04 | 9.7999E-06 | -1.1394E-06 | 5.1362E-08 | -8.2813E-10 |
| 4 | 0.326841 | 9.9264E-05 | -3.8859E-06 | 6.8681E-07 | -5.31E-08 | 1.3442E-09 |
| 8 | 1.3154 | 2.9828E-05 | -3.2397E-07 | -4.7304E-09 | 5.1619E-10 | -4.3113E-12 |
| 9 | 0.88774 | -5.4506E-05 | 1.6221E-07 | -3.0028E-08 | 5.5189E-10 | -2.935E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | Example 6 (tables 16 to 18) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.97 | mm | 0.04 | printed | Example 6 (tables 16 to 18) in text.md |
| f_2 | focal length | position 2 | 34.8 | mm | 0.139 | printed | Example 6 (tables 16 to 18) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 17.44 | mm | 0.04 | printed | Example 6 (tables 16 to 18) in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | Example 6 (tables 16 to 18) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 31.69 | mm | 0.04 | printed | Example 6 (tables 16 to 18) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 18 names surfaces 4, 5, 8 and 9 as aspheric. The first two are 3 and 4, as the asterisks of
  table 16 and the other examples show.
- Stop: the text calls its place optional and prefers the space between surfaces 4 and 5.
- The table was read by an AI from the text of the patent and traced before it was taken.
