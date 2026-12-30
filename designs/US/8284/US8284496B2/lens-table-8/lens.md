# Zoom lens, 10 elements, 5.086 to 17.17 mm, f/3.25 to 5.45

- lens: US8284496B2/lens-table-8
- source: US8284496B2
- example: Lens table 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, conic
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 5.086 to 17.17
- f_number: 3.25 to 5.45
- half_field_deg: 37.81 to 12.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and electronic pickup
apparatus using the same". It has 10 elements with spherical surfaces only. The focal length is
5.086 to 17.17 mm at f/3.25 to 5.45, with a half field of 37.81 to 12.85 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.086 | 3.251 | 37.8095 | 0.3 | 15.63 | 3.139 | 4.542 |
| 2 | 17.17 | 5.452 | 12.85 | 8.86 | 7.39 | 13.84 | 3.894 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8964 | 0.9 | 1.94595 / 17.98 | element 1 |
| 2 | 16.5301 | 3.8 | 1.59201 / 67.02 | element 2 |
| 3 | -1470.7525 | d3 | air | conic |
| 4 | 89.7363 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 6.4923 | 3.0472 | air |  |
| 6 | 3533.2262 | 0.7 | 1.77377 / 47.17 | element 4, conic |
| 7 | 6.4369 | 0.2 | air | conic |
| 8 | 6.5171 | 0.85 | 1.72151 / 29.23 | element 5, conic |
| 9 | 12.7331 | 0.3 | air | conic |
| 10 | 9.7949 | 1.79 | 1.92286 / 18.9 | element 6 |
| 11 | 18.3686 | d11 | air |  |
| 12 | infinity | -0.1 | air | stop |
| 13 | 5.9399 | 3.32 | 1.59201 / 67.02 | element 7, conic |
| 14 | -16.8713 | 0.14 | air | conic |
| 15 | 6.5405 | 1.88 | 1.497 / 81.54 | element 8 |
| 16 | -8.479 | 0.39 | 1.61293 / 37 | element 9 |
| 17 | 3.6221 | d17 | air |  |
| 18 | 126339.7743 | 2.72 | 1.53071 / 55.69 | element 10, conic |
| 19 | -10.9935 | d19 | air | conic |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 3 | -1 |
| 6 | -1 |
| 7 | -1 |
| 8 | -1 |
| 9 | -1 |
| 13 | -1 |
| 14 | -1 |
| 18 | -1 |
| 19 | -1 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.086 | mm | 0.0203 | printed | lens table of Lens table 8 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.98 | mm | 0.0239 | printed | lens table of Lens table 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.8095 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Lens table 8 in text.md |
| f_2 | focal length | position 2 | 17.17 | mm | 0.0687 | printed | lens table of Lens table 8 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.332 | mm | 0.0213 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
