# Zoom lens, 10 elements, 3 to 30 mm, f/1.81 to 2.9

- lens: US5572277A/example-4
- source: US5572277A
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 30
- f_number: 1.81 to 2.9
- half_field_deg: 38.2 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 3 to 30 mm at f/1.81 to 2.9, with a half field of 38.2 to 4.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3 | 1.81 | 38.2 | 0.6 | 9.525 | 6.914 | 0.8 | 1.854 | 1.270075 |
| 2 | 9.63 | 2.73 | 13.8 | 10.417 | 4.284 | 2.193 | 1.5 | 5.875 | 1.269983 |
| 3 | 30 | 2.9 | 4.5 | 23.269 | 1.8 | 1.5 | 3.254 | 4.814 | 1.269397 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5746 | 1.0005 | 1.80518 / 25.43 | element 1 |
| 2 | 19.8939 | 4.1324 | 1.72 / 50.25 | element 2 |
| 3 | 125.3564 | 0.15 | air |  |
| 4 | 28.6682 | 2.4117 | 1.6968 / 55.52 | element 3 |
| 5 | 94.5524 | d5 | air |  |
| 6 | 67.4469 | 0.7 | 1.72916 / 54.68 | element 4 |
| 7 | 4.4654 | 2.9269 | air |  |
| 8 | -16.2141 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 5.8247 | 1.7414 | 1.84666 / 23.78 | element 6 |
| 10 | 11.8089 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 7.2138 | 2.5218 | 1.66524 / 55.12 | element 7, asphere |
| 13 | 29.3987 | 0.562 | air |  |
| 14 | 12.3117 | 0.75 | 1.84666 / 23.78 | element 8 |
| 15 | 5.8164 | 0.4916 | air |  |
| 16 | 6.5358 | 3.8307 | 1.48749 / 70.2 | element 9 |
| 17 | -10.3752 | d17 | air |  |
| 18 | 6.8793 | 1 | 1.51633 / 64.15 | element 10, asphere |
| 19 | 8.3071 | d19 | air |  |
| 20 | infinity | 1.6 | 1.5242 / 70.2 |  |
| 21 | infinity | 2.9 | 1.54771 / 62.83 |  |
| 22 | infinity | 1.2 | air |  |
| 23 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | 0 | -2.8051E-04 | -3.593E-06 |
| 18 | 0 | -4.9126E-04 | -1.9754E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 9.63 | mm | 0.0385 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.27 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.27 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.27 | mm | 0.015 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 35.9971). The
  back focus fits at all positions, so the printed 30 mm is probably a misprint for 36.
