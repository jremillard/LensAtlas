# Zoom lens, 13 elements, 6.1 to 89.99 mm, f/2.9 to 4.29

- lens: US7630141B2/example-1
- source: US7630141B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.1 to 89.99
- f_number: 2.9 to 4.29
- half_field_deg: 30.3 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the zoom lens". It has 13 elements and one aspheric surface. The focal length is 6.1 to 89.99 mm at
f/2.9 to 4.29, with a half field of 30.3 to 2.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.1 | 2.9 | 30.3 | 0.7 | 19.78 | 1.5 | 8.76 | 5.58 | 1.904159 |
| 2 | 23.4 | 3.26 | 8.7 | 23.5 | 3.83 | 3.55 | 8.45 | 11.94 | 1.902644 |
| 3 | 89.99 | 4.29 | 2.3 | 38.58 | 1.53 | 3.65 | 20.13 | 3.44 | 1.894502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.9695 | 1.3 | 1.8061 / 33.3 | element 1 |
| 2 | 32.9073 | 4.5 | 1.496999 / 81.5 | element 2 |
| 3 | -111.7649 | 0.1 | air |  |
| 4 | 26.742 | 2.4 | 1.603112 / 60.6 | element 3 |
| 5 | 52.6149 | d5 | air |  |
| 6 | 28.2339 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 6.139 | 2.6 | air |  |
| 8 | -22.7407 | 0.6 | 1.696797 / 55.5 | element 5 |
| 9 | 23.8455 | 0.4 | air |  |
| 10 | 12.0313 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 37.6285 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 13.813 | 2 | 1.6935 / 53.2 | element 7 |
| 14 | -95.8833 | 3 | air | asphere |
| 15 | 51.595 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 10.7382 | 0.272 | air |  |
| 17 | 11.7596 | 1.7 | 1.603112 / 60.6 | element 9 |
| 18 | -18.7628 | d18 | air |  |
| 19 | 29.5071 | 1.2 | 1.761821 / 26.5 | element 10 |
| 20 | 51.5358 | 0.6 | 1.603112 / 60.6 | element 11 |
| 21 | 10.0344 | d21 | air |  |
| 22 | 18.6244 | 3.2 | 1.804 / 46.6 | element 12 |
| 23 | -12.1545 | 0.6 | 1.805181 / 25.4 | element 13 |
| 24 | -54.279 | d24 | air |  |
| 25 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -1415.07 | -5.53469E-05 | 7.53066E-06 | -1.4927E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.27 | mm | 0.0331 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 23.4 | mm | 0.0936 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.63 | mm | 0.0585 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 89.99 | mm | 0.36 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.14 | mm | 0.045 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
