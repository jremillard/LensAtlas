# Zoom lens, 11 elements, 1 to 1.4 mm, f/4

- lens: US4196968A/example-4
- source: US4196968A
- example: Example 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.4
- f_number: 4
- half_field_deg: 47.3 to 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide angle zoom lens system". It
has 11 elements and one aspheric surface. The focal length is 1 to 1.4 mm at f/4, with a half field
of 47.3 to 37.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0586 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d22 |
|---|---|---|---|---|---|
| 1 | 1 | 4 | 47.3 | 0.5273 | 1.805955 |
| 2 | 1.2 | 4 | not given | 0.2227 | 2.024232 |
| 3 | 1.4 | 4 | 37.7 | 0.0226 | 2.2244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5388 | 0.2441 | 1.48749 / 70.1 | element 1 |
| 2 | 6.5644 | 0.0049 | air |  |
| 3 | 1.6844 | 0.0879 | 1.804 / 46.6 | element 2, asphere |
| 4 | 0.6835 | 0.415 | air |  |
| 5 | -9.7648 | 0.0732 | 1.804 / 46.6 | element 3 |
| 6 | 1.2853 | 0.1992 | air |  |
| 7 | 1.3068 | 0.1367 | 1.80518 / 25.4 | element 4 |
| 8 | 3.8921 | d8 | air |  |
| 9 | 6.6455 | 0.2529 | 1.834 / 37.2 | element 5 |
| 10 | -2.7428 | 0.127 | air |  |
| 11 | 1.6557 | 0.1499 | 1.834 / 37.2 | element 6 |
| 12 | 27.9064 | 0.0859 | air |  |
| 13 | -0.9111 | 0.1445 | 1.84666 / 23.9 | element 7 |
| 14 | -1.662 | 0.0327 | air |  |
| 15 | -2.4266 | 0.1108 | 1.50048 / 65.9 | element 8 |
| 16 | -1.1002 | 0.0273 | air |  |
| 17 | -16.1119 | 0.1382 | 1.84666 / 23.9 | element 9 |
| 18 | 1.4403 | 0.0923 | air |  |
| 19 | -5.2884 | 0.1465 | 1.50048 / 65.9 | element 10 |
| 20 | -0.9789 | 0.0049 | air |  |
| 21 | 4.5065 | 0.1465 | 1.51821 / 65 | element 11 |
| 22 | -2.2867 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 4.09896E-02 | 5.93034E-03 | -1.67327E-02 | 1.57683E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.008 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 1.4 | mm | 0.0056 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 21 is printed as -4.5065 and taken as 4.5065. The patent
  prints the path of a ray through all surfaces, and it follows only with the positive radius. So do
  the printed focal lengths and the printed length of 4.952.
- The space 8 of the middle position, 0.2227, gives the focal length 1.207. With 0.2327 it would be
  1.200. It is kept as printed.
