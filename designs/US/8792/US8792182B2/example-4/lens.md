# Zoom lens, 13 elements, 3.63 to 240 mm, f/2.87 to 8.5

- lens: US8792182B2/example-4
- source: US8792182B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.63 to 240
- f_number: 2.87 to 8.5
- half_field_deg: 41.87 to 0.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 3.63 to 240 mm at f/2.87
to 8.5, with a half field of 41.87 to 0.93 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.09 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.63 | 2.87 | 41.87 | 0.5 | 27.68 | 17.41 | 1.63 | 2.76 | 9.16 | 1.003771 |
| 2 | 14.22 | 5 | 15.24 | 19.82 | 9.14 | 2.5 | 2.09 | 7.08 | 19.36 | 0.998864 |
| 3 | 240 | 8.5 | 0.93 | 76.77 | 0.98 | 0.03 | 14.83 | 28.23 | 4.63 | 1.024765 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.862 | 0.5 | 1.883 / 40.8 | element 1 |
| 2 | 49.564 | 6.7 | 1.59282 / 68.6 | element 2 |
| 3 | -1412.227 | 0.18 | air |  |
| 4 | 45.784 | 4 | 1.43875 / 94.9 | element 3 |
| 5 | 223.283 | d5 | air |  |
| 6 | 685.261 | 0.5 | 1.883 / 40.8 | element 4, asphere |
| 7 | 8.346 | 5.69 | air | asphere |
| 8 | -43.814 | 0.5 | 1.7725 / 49.6 | element 5 |
| 9 | 28.099 | 0.2 | air |  |
| 10 | 17.969 | 2.4 | 2.00178 / 19.3 | element 6 |
| 11 | 77.754 | d11 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | 9.226 | 3 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -94.279 | 1.25 | air | asphere |
| 15 | 40.039 | 0.5 | 1.64769 / 33.8 | element 8 |
| 16 | 10.107 | 0.4 | air |  |
| 17 | 12.963 | 0.5 | 1.804 / 46.6 | element 9 |
| 18 | 7.37 | 3.45 | 1.48749 / 70.2 | element 10 |
| 19 | -25.998 | 0.3 | air |  |
| 20 | infinity | d20 | air |  |
| 21 | 48.687 | 0.5 | 1.48749 / 70.2 | element 11 |
| 22 | 16.141 | d22 | air |  |
| 23 | 21.359 | 2.05 | 1.7859 / 44.2 | element 12 |
| 24 | -48.9 | 0.5 | 1.94595 / 18 | element 13 |
| 25 | -407.414 | d25 | air |  |
| 26 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 3175.93 | 1.23111E-05 | 3.78879E-08 | -8.77141E-11 | 0 |
| 7 | -0.000883033 | -1.34925E-05 | -3.39607E-07 | -5.98988E-09 | 0 |
| 13 | -0.295489 | -7.85697E-05 | -6.47947E-07 | -1.51573E-08 | 2.62605E-10 |
| 14 | -148.533 | -9.95689E-06 | -7.51143E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.63 | mm | 0.0145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.22 | mm | 0.0569 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 240 | mm | 0.96 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
