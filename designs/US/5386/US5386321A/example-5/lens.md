# Zoom lens, 5 elements, 39.1 to 68 mm, f/4.6 to 8

- lens: US5386321A/example-5
- source: US5386321A
- example: Example 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 68
- f_number: 4.6 to 8
- half_field_deg: 28.9 to 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 5 elements and 3
aspheric surfaces. The focal length is 39.1 to 68 mm at f/4.6 to 8, with a half field of 28.9 to
17.6 degrees. The table gives 3 positions.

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
| 1 | 39.1 | 4.6 | 28.9 | 13.2916 | 8.733621 |
| 2 | 51.6 | 6 | 22.7 | 7.5513 | 21.761859 |
| 3 | 68 | 8 | 17.6 | 3.1994 | 38.930627 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.5479 | 2 | 1.49216 / 57.5 | element 1 |
| 2 | 50.8906 | 6.643 | air | asphere |
| 3 | 60.5568 | 1.6 | 1.5927 / 35.29 | element 2 |
| 4 | 16.6254 | 5.783 | 1.49782 / 66.83 | element 3 |
| 5 | -15.1887 | 0.936 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -36.3535 | 4.236 | 1.49216 / 57.5 | element 4, asphere |
| 8 | -22.5844 | 5.557 | air | asphere |
| 9 | -11.0049 | 1.886 | 1.48749 / 70.2 | element 5 |
| 10 | -193.7938 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.2967 | 7.6367E-05 | 2.0592E-07 | 2.7824E-09 | 4.8829E-11 |
| 7 | 0 | 9.3729E-06 | 1.2606E-07 | -3.0141E-09 | 0 |
| 8 | 0.0044 | -4.3684E-05 | 6.4361E-07 | -1.5684E-08 | 6.1362E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 51.6 | mm | 0.206 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68 | mm | 0.272 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
