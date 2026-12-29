# Zoom lens, 5 elements, 39.1 to 58.2 mm, f/4.8 to 7.1

- lens: US5386321A/example-4
- source: US5386321A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 58.2
- f_number: 4.8 to 7.1
- half_field_deg: 28.9 to 20.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 3
aspheric surfaces. The focal length is 39.1 to 58.2 mm at f/4.8 to 7.1, with a half field of 28.9 to
20.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.1 | 4.8 | 28.9 | 8.4864 | 12.016363 |
| 2 | 47.7 | 5.8 | 24.35 | 5.5804 | 20.619998 |
| 3 | 58.2 | 7.1 | 20.35 | 3.2 | 31.104511 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.7616 | 2 | 1.49216 / 57.5 | element 1 |
| 2 | 52.9242 | 1.999 | air | asphere |
| 3 | 72.9627 | 1.6 | 1.5927 / 35.29 | element 2 |
| 4 | 17.5841 | 9.104 | 1.48749 / 70.2 | element 3 |
| 5 | -12.469 | 0.8 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -30.5323 | 3.085 | 1.49216 / 57.5 | element 4, asphere |
| 8 | -24.0804 | 4.922 | air | asphere |
| 9 | -8.071 | 1.886 | 1.48749 / 70.2 | element 5 |
| 10 | -32.6435 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.2414 | 1.3474E-04 | 5.924E-07 | 7.5852E-10 | 3.1983E-10 |
| 7 | 0 | 8.0691E-05 | 7.4704E-08 | 1.3882E-08 | 0 |
| 8 | -2.1257 | -6.6285E-05 | 6.5601E-07 | -4.5874E-08 | 4.0598E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 47.7 | mm | 0.191 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
