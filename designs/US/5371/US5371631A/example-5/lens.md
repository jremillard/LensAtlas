# Zoom lens, 9 elements, 21.06 to 34.93 mm, f/3.5 to 4.5

- lens: US5371631A/example-5
- source: US5371631A
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.06 to 34.93
- f_number: 3.5 to 4.5
- half_field_deg: 46.04 to 32.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide angle zoom lens system". It has 9
elements and 2 aspheric surfaces. The focal length is 21.06 to 34.93 mm at f/3.5 to 4.5, with a half
field of 46.04 to 32.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 21.06 | 3.5 | 46.04 | 1 | 10.57 | 4.354595 |
| 2 | 27.16 | 4 | 39.67 | 1.721 | 4.968 | 14.377527 |
| 3 | 34.93 | 4.5 | 32.51 | 1.185 | 1 | 26.349962 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.1669 | 1.436 | 1.618 / 63.38 | element 1 |
| 2 | 12.9482 | 3.288 | air |  |
| 3 | 20.6727 | 6.249 | 1.7495 / 35.27 | element 2 |
| 4 | 248.0873 | 2.653 | air |  |
| 5 | -114.363 | 3.284 | 1.75084 / 27.69 | element 3 |
| 6 | 24.0534 | 3.402 | 1.755 / 52.33 | element 4 |
| 7 | 195.9447 | d7 | air |  |
| 8 | 27.3467 | 1.973 | 1.6968 / 56.49 | element 5 |
| 9 | -27.3019 | 0.355 | air |  |
| 10 | -15.7135 | 2.418 | 1.59551 / 39.21 | element 6 |
| 11 | 94.0988 | 0.129 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 118.4976 | 3.321 | 1.6968 / 56.49 | element 7 |
| 14 | -14.6767 | d14 | air | asphere |
| 15 | -26.0254 | 2.559 | 1.6583 / 57.33 | element 8 |
| 16 | -16.1982 | 3.454 | air | asphere |
| 17 | -11.393 | 1.7 | 1.67 / 57.33 | element 9 |
| 18 | -129.4054 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | 5.8865E-05 | 1.8619E-07 | 1E-09 |
| 16 | 0 | -2.2549E-05 | 3.6012E-08 | 1.8034E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.06 | mm | 0.0842 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 27.16 | mm | 0.109 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 34.93 | mm | 0.14 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 16: the patent prints 2.2549e-05. With that number rays don't focus. With the
  opposite sign they do, at all positions, so the printed number is a misprint and -2.2549e-05 is
  used.
