# Zoom lens, 10 elements, 4.4 to 26.5 mm, f/2.38 to 4.64

- lens: US9329371B2/example-3
- source: US9329371B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.4 to 26.5
- f_number: 2.38 to 4.64
- half_field_deg: 44.3 to 8.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 10 elements and 4 aspheric surfaces. The focal length is 4.4 to
26.5 mm at f/2.38 to 4.64, with a half field of 44.3 to 8.51 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.37724 | 44.2967 | 0.5 | 16.01226 | 4.46719 | 3.87917 | 0.600119 |
| 2 | 6.95 | 2.77048 | 31.3813 | 3.14652 | 9.79785 | 6.57931 | 4.9366 | 0.600153 |
| 3 | 11.95 | 3.3512 | 18.653 | 8.0861 | 5.31731 | 9.88487 | 6.65675 | 0.600214 |
| 4 | 26.49998 | 4.64346 | 8.50753 | 16.69326 | 2.35001 | 21.33489 | 4.98046 | 0.600414 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.9123 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 23.0576 | 3.2196 | 1.882997 / 40.76 | element 2 |
| 3 | 4052.2893 | d3 | air |  |
| 4 | 76.7137 | 0.8 | 1.8061 / 40.73 | element 3 |
| 5 | 5.5125 | 4.0878 | air | asphere |
| 6 | -12.7616 | 0.4 | 1.754998 / 52.32 | element 4 |
| 7 | 112.2377 | 0.2 | air |  |
| 8 | 19.5926 | 1.5432 | 1.945944 / 17.98 | element 5 |
| 9 | -148.8716 | d9 | air |  |
| 10 | infinity | 0.3 | air | stop |
| 11 | 7.2972 | 2.0489 | 1.6935 / 53.2 | element 6, asphere |
| 12 | -29.3123 | 0.2 | air | asphere |
| 13 | 10.7162 | 2.1519 | 1.49782 / 82.52 | element 7 |
| 14 | -21.7754 | 0.4288 | 1.903658 / 31.31 | element 8 |
| 15 | 6.3577 | 0.9862 | air |  |
| 16 | 71.0409 | 1.4296 | 1.49782 / 82.52 | element 9 |
| 17 | -9.4623 | d17 | air |  |
| 18 | 13.32 | 1.6353 | 1.592014 / 67.02 | element 10, asphere |
| 19 | 40 | d19 | air |  |
| 20 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.6 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.7393E-04 | 2.2003E-06 | -3.0346E-07 |
| 11 | 0 | -2.2262E-04 | 0 | 0 |
| 12 | 0 | 2.2223E-04 | 8.3601E-07 | 0 |
| 18 | 0 | 2.1399E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.2967 deg, position 1 | 3.65 | mm | 0.073 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 6.95 | mm | 0.0278 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.60001 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 11.95 | mm | 0.0478 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.60001 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 26.49998 | mm | 0.106 | printed | lens table of Example 3 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.60003 | mm | 0.0132 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
