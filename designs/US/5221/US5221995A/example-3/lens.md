# Zoom lens, 12 elements, 8.24 to 46.56 mm, f/1.4

- lens: US5221995A/example-3
- source: US5221995A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.24 to 46.56
- f_number: 1.4
- half_field_deg: 25.4 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 12 elements with
spherical surfaces only. The focal length is 8.24 to 46.56 mm at f/1.4, with a half field of 25.4 to
4.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d5 | d11 | d13 | d28 |
|---|---|---|---|---|---|---|
| 1 | 8.24 | 25.4 | 0.8 | 19.49 | 4.44 | 6.5 |
| 2 | 28 | not given | 17.27 | 2.07 | 5.4 | 6.5 |
| 3 | 46.56 | 4.8 | 21.18 | 2.8 | 0.75 | 6.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.496 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 28.029 | 7.77 | 1.60311 / 60.7 | element 2 |
| 3 | 271.301 | 0.1 | air |  |
| 4 | 28.624 | 5.15 | 1.6968 / 55.5 | element 3 |
| 5 | 85.195 | d5 | air |  |
| 6 | 31.481 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 7.72 | 4.43 | air |  |
| 8 | -23.298 | 1 | 1.7725 / 49.6 | element 5 |
| 9 | 30.825 | 0.1 | air |  |
| 10 | 17.222 | 2.33 | 1.84666 / 23.9 | element 6 |
| 11 | -3883.82 | d11 | air |  |
| 12 | -21.42 | 1 | 1.76182 / 26.5 | element 7 |
| 13 | -69.988 | d13 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 | filter or cover plate |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 1 | air | stop |
| 17 | 43.079 | 3.45 | 1.7725 / 49.6 | element 8 |
| 18 | -23.369 | 0.1 | air |  |
| 19 | 13.639 | 3.23 | 1.6968 / 55.5 | element 9 |
| 20 | 120.812 | 0.93 | air |  |
| 21 | -39.961 | 1 | 1.80518 / 25.4 | element 10 |
| 22 | 43.056 | 7.73 | air |  |
| 23 | 15.111 | 1 | 1.80518 / 25.4 | element 11 |
| 24 | 8.249 | 0.53 | air |  |
| 25 | 11.625 | 2.32 | 1.6968 / 55.5 | element 12 |
| 26 | -66.441 | 0.5 | air |  |
| 27 | infinity | 4.7 | 1.49782 / 66.8 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.24 | mm | 0.033 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.5 | mm | 0.04944 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 6.5 | mm | 0.168 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 46.56 | mm | 0.186 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 6.5 | mm | 0.27936 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 18 is -23.369, the patent text has -12.369. Only near
  this value do the three printed focal lengths follow and the printed back focus of 6.5 mm; with
  the printed radius all focal lengths come out a third too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
