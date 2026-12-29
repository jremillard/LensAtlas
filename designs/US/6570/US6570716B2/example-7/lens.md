# Zoom lens, 8 elements, 29.008 to 108.548 mm, f/4.96 to 13.6

- lens: US6570716B2/example-7
- source: US6570716B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.008 to 108.548
- f_number: 4.96 to 13.6
- half_field_deg: 36.7 to 11.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera comprising
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 29.008 to 108.548 mm at
f/4.96 to 13.6, with a half field of 36.7 to 11.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d10 | d16 |
|---|---|---|---|---|---|
| 1 | 29.008 | 4.96 | 36.705 | 13.01 | 6.899995 |
| 2 | 56.087 | 8.2 | 21.33 | 5.4 | 33.14562 |
| 3 | 108.548 | 13.6 | 11.335 | 1.46 | 83.943567 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.792 | 2.95 | 1.788 / 47.37 | element 1 |
| 2 | 154.274 | 0.2 | air |  |
| 3 | 26.083 | 2.1 | 1.68893 / 31.07 | element 2 |
| 4 | 1000 | 0.89 | air | asphere |
| 5 | -45.109 | 1.2 | 1.79952 / 42.22 | element 3 |
| 6 | 20.596 | 3.75 | 1.48749 / 70.23 | element 4 |
| 7 | -18.034 | 0.2 | air |  |
| 8 | 23.912 | 4.09 | 1.497 / 81.54 | element 5 |
| 9 | -15.803 | 1 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -41.963 | 2 | 1.58423 / 30.5 | element 6, asphere |
| 12 | -39.563 | 0.2 | air |  |
| 13 | -219.888 | 2.3 | 1.62004 / 36.26 | element 7 |
| 14 | -40.138 | 4.36 | air |  |
| 15 | -10.5 | 1.6 | 1.741 / 52.64 | element 8 |
| 16 | -120.475 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.10296E-04 | 3.72605E-07 | 1.28947E-08 | -1.78291E-10 |
| 11 | -65.113 | -4.41242E-05 | 1.48121E-06 | -1.23117E-08 | 8.72697E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.008 | mm | 0.116 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 6.91 | mm | 0.0276 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 56.087 | mm | 0.224 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 33.18 | mm | 0.133 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 108.548 | mm | 0.434 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 84.08 | mm | 0.336 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
