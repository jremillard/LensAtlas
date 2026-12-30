# Zoom lens, 10 elements, 8.1 to 31.34 mm, f/2.8 to 4.3

- lens: US7580201B2/embodiment-3
- source: US7580201B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 31.34
- f_number: 2.8 to 4.3
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asia Optical Co., Inc from the patent "Zoom lens system". It has 10 elements and 4
aspheric surfaces. The focal length is 8.1 to 31.34 mm at f/2.8 to 4.3. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.8 | not given | 0.3 | 16.6961 | 3.915 | 3.6258 | 4.661634 |
| 2 | 16.07 | not given | not given | 10.477 | 6.886 | 1.14 | 7.296 | 5.405838 |
| 3 | 31.34 | 4.3 | not given | 19.779 | 0.8 | 1 | 15 | 3.744978 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2249 | 5.96 | 1.4875 / 70.23 | element 1 |
| 2 | -109.5612 | 0.6 | air |  |
| 3 | -70.5909 | 1.1 | 1.8466 / 23.78 | element 2 |
| 4 | -94.8783 | d4 | air |  |
| 5 | -3516.7 | 2.4 | 1.5855 / 29.9 | element 3, asphere |
| 6 | 8.2874 | 5.823 | air | asphere |
| 7 | -18.1746 | 2.4 | 1.4875 / 70.23 | element 4 |
| 8 | 16.8287 | 4.443 | 1.8052 / 25.43 | element 5 |
| 9 | -107.6307 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 11.7692 | 0.08 | 1.52 / 52 | element 6, asphere |
| 12 | 11.0687 | 5.3 | 1.5688 / 56.36 | element 7 |
| 13 | -22.8689 | 0.1 | air |  |
| 14 | 12.4824 | 4.066 | 1.7432 / 49.3 | element 8 |
| 15 | -66.7229 | 0.741 | 1.8466 / 23.8 | element 9 |
| 16 | 6.8443 | d16 | air |  |
| 17 | 10.2937 | 4.8 | 1.5247 / 56.2 | element 10, asphere |
| 18 | 159.0927 | 0 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 6.0725E-05 | -2.8236E-07 | 4.7037E-10 | 9.4522E-13 |
| 6 | 0 | 2.2893E-05 | 8.292E-07 | -8.5921E-09 | 0 |
| 11 | 0 | -1.49E-04 | 5.9831E-07 | -4.0203E-08 | 7.8332E-10 |
| 17 | 0 | -7.7792E-05 | 6.6779E-07 | -1.4069E-08 | 6.3954E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16.07 | mm | 0.0643 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 31.34 | mm | 0.125 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
