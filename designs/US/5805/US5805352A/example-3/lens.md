# Zoom lens, 4 elements, 39.33 to 67.55 mm, f/4.7 to 8

- lens: US5805352A/example-3
- source: US5805352A
- example: Example 3 in text.md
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
| 1 | 39.33 | 4.7 | 28.8 | 14.833 | 6.83 |
| 2 | 51.54 | 6.1 | 22.75 | 7.804 | 21.4 |
| 3 | 67.55 | 8 | 17.75 | 2.437 | 40.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -565.0367 | 8.1924 | 1.5927 / 35.29 | element 1, asphere |
| 2 | 22.4109 | 11.1872 | 1.62041 / 60.27 | element 2 |
| 3 | -19.5995 | 1 | air |  |
| 4 | infinity | d4 | air | stop |
| 5 | -71.5713 | 3.5 | 1.51742 / 52.41 | element 3, asphere |
| 6 | -87.4041 | 7.6656 | air | asphere |
| 7 | -11.0211 | 1.5 | 1.51633 / 64.15 | element 4 |
| 8 | -24.6833 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -11.9366 | -5.0623E-05 | 9.7574E-08 | -2.9818E-09 | 7.8179E-12 |
| 5 | -3.9999 | 3.5323E-05 | 1.5044E-06 | -4.6772E-08 | 3.3093E-10 |
| 6 | 0 | -5.1553E-06 | 9.8693E-07 | -2.5089E-08 | 1.0777E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.33 | mm | 0.157 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.83 | mm | 0.05 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 51.54 | mm | 0.206 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 21.4 | mm | 0.05 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 67.55 | mm | 0.27 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 40.5 | mm | 0.05 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces d stand one line apart from the radii in the text of the patent; they are numbered with
  the radii here.
- The table was read by an AI from the text of the patent and traced before it was taken.
