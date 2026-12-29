# Zoom lens, 5 elements, 39.1 to 58.2 mm, f/5.4 to 8

- lens: US5386321A/example-2
- source: US5386321A
- example: Example 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 58.2
- f_number: 5.4 to 8
- half_field_deg: 28.9 to 20.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and one
aspheric surface. The focal length is 39.1 to 58.2 mm at f/5.4 to 8, with a half field of 28.9 to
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
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.1 | 5.4 | 28.9 | 15.1667 | 9.709586 |
| 2 | 47.7 | 6.6 | 24.35 | 7.9333 | 22.096222 |
| 3 | 58.2 | 8 | 20.35 | 2.0013 | 37.197035 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.429 | 2 | 1.49216 / 57.5 | element 1 |
| 2 | 18.4496 | 2.2 | air | asphere |
| 3 | infinity | 2 | air | stop |
| 4 | -26.7392 | 2.137 | 1.62096 / 35.88 | element 2 |
| 5 | 33.3053 | 4.645 | 1.6968 / 56.49 | element 3 |
| 6 | -15.3801 | d6 | air |  |
| 7 | -58.4901 | 3 | 1.53256 / 45.91 | element 4 |
| 8 | -30.7889 | 6.584 | air |  |
| 9 | -21.451 | 1.64 | 1.62041 / 60.06 | element 5 |
| 10 | 366.8262 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.2977 | -3.7658E-05 | 4.0754E-07 | -1.2031E-07 | 3.2719E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 47.7 | mm | 0.191 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 58.2 | mm | 0.233 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
