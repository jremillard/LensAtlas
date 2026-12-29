# Zoom lens, 3 elements, 1.9 to 3.6 mm, f/3.19 to 4.1

- lens: US6515805B2/example-3
- source: US6515805B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1.9 to 3.6
- f_number: 3.19 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens device". It has 3 elements and 5
aspheric surfaces. The focal length is 1.9 to 3.6 mm at f/3.19 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d9 |
|---|---|---|---|---|---|---|
| 1 | 1.9 | 3.19 | not given | 3.837 | 0.8 | 1.199747 |
| 2 | 2.8 | 3.65 | not given | 1.842 | 1.254 | 1.255645 |
| 3 | 3.6 | 4.1 | not given | 0.8 | 1.792 | 1.223882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.444 | 0.8 | 1.58913 / 61.11 | element 1, asphere |
| 2 | 1.8 | d2 | air | asphere |
| 3 | 1.928 | 1.413 | 1.5834 / 30.23 | element 2, asphere |
| 4 | 1.603 | 0.1 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 1.6 | 1.15 | 1.5168 / 64.2 | element 3, asphere |
| 7 | -2.678 | d7 | air | asphere |
| 8 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 9 | infinity | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -9.3755E-03 | 9.1669E-03 | -2.1303E-03 | 1.4652E-04 |
| 2 | 0 | -2.4926E-02 | 3.2313E-02 | -1.1464E-02 | 0 |
| 3 | 0 | -3.0635E-03 | -3.7628E-02 | 2.5327E-02 | 0 |
| 6 | 0 | -7.0794E-02 | 5.0525E-01 | -9.2562E-01 | 0 |
| 7 | 0.0781 | 5.1054E-03 | 1.1223E-01 | -9.5389E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.9 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 2.8 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 3.6 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
