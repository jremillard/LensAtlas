# Zoom lens, 10 elements, 7.88 to 22.46 mm, f/3.01 to 5.1

- lens: US7369326B2/example-3
- source: US7369326B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.88 to 22.46
- f_number: 3.01 to 5.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photot Imaging, Inc. from the patent "Imaging optical system and image
pickup apparatus". It has 10 elements and 4 aspheric surfaces. The focal length is 7.88 to 22.46 mm
at f/3.01 to 5.1. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d18 |
|---|---|---|---|---|---|---|
| 1 | 7.88 | 3.01 | not given | 0.5 | 9.33 | 1.67 |
| 2 | 13.4 | 3.92 | not given | 3.98 | 4.77 | 6.27 |
| 3 | 22.46 | 5.1 | not given | 7.58 | 1.59 | 12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.172 | 0.73 | 1.99269 / 17.46 | element 1 |
| 2 | 30.653 | 0.12 | air | asphere |
| 3 | 30.098 | 2.65 | 1.87317 / 34.37 | element 2 |
| 4 | -47.904 | d4 | air |  |
| 5 | -51.643 | 0.6 | 1.883 / 40.79 | element 3 |
| 6 | 11.415 | 1.87 | air |  |
| 7 | infinity | 14.34 | air |  |
| 8 | infinity | 0.5 | air |  |
| 9 | 32.076 | 0.6 | 1.59849 / 51.34 | element 4 |
| 10 | 8.636 | 1.13 | 1.84666 / 23.82 | element 5 |
| 11 | 15.501 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 7.275 | 7.35 | 1.80451 / 46.34 | element 6 |
| 14 | -11.933 | 0.14 | air |  |
| 15 | -10.619 | 0.6 | 1.98547 / 19.23 | element 7 |
| 16 | 61.892 | 3.13 | air | asphere |
| 17 | 39.012 | 3.1 | 1.84666 / 23.82 | element 8 |
| 18 | 8.511 | d18 | air |  |
| 19 | 51.651 | 0.7 | 1.883 / 40.79 | element 9 |
| 20 | 25 | 0.9 | air |  |
| 21 | 14.872 | 3.52 | 1.53048 / 55.72 | element 10, asphere |
| 22 | -10.122 | 1.65 | air | asphere |
| 23 | infinity | 0.8 | 1.54426 / 69.6 |  |
| 24 | infinity | 0.1 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 8.13303E-06 | 6.55446E-09 | -1.38923E-10 | 3.75804E-12 |
| 16 | 0 | 9.63921E-04 | 2.4366E-05 | 2.25877E-07 | 8.50646E-08 |
| 21 | 0 | 7.84314E-06 | -9.3864E-07 | -1.06675E-07 | 0 |
| 22 | 0 | 3.44265E-04 | 5.38542E-07 | -3.26559E-07 | 3.91953E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.88 | mm | 0.0315 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.4 | mm | 0.0536 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.46 | mm | 0.0898 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text has the stop between the second and the third lens group. Surface 12 is the plane there.
- The patent prints the labels A8 A8 for the last two terms of surface 2, and A4 A6 A4 A6 for the
  four of surface 16. They are read as A8 A10 and A4 A6 A8 A10.
