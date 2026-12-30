# Zoom lens, 6 elements, 36.27 to 69.826 mm, f/4.662 to 7.041

- lens: US6064531A/example-7
- source: US6064531A
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.27 to 69.826
- f_number: 4.662 to 7.041
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 36.27 to 69.826 mm at f/4.662 to 7.041. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 36.27 | 4.662 | not given | 2.76333 | 10.27424 | 9.884546 |
| 2 | 69.826 | 7.041 | not given | 12.01498 | 1 | 35.376969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.5144 | 2.6 | 1.6516 / 58.52 | element 1 |
| 2 | 40.5816 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 25.5818 | d3 | air |  |
| 4 | infinity | 2.3321 | air | stop |
| 5 | -8.0334 | 1.3226 | 1.84666 / 23.78 | element 3 |
| 6 | -10.6708 | 0.1 | air |  |
| 7 | -135.1863 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -10.5016 | d8 | air | asphere |
| 9 | -26.3278 | 2.5 | 1.6398 / 34.48 | element 5 |
| 10 | -19.7764 | 2.499 | air |  |
| 11 | -11.4612 | 1.9 | 1.52542 / 55.78 | element 6, asphere |
| 12 | 530.5874 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.0518E-04 | -1.2249E-06 | 7.0692E-08 | -9.2855E-10 |
| 11 | 0 | 8.5254E-05 | 9.4307E-07 | -1.2857E-08 | 9.7299E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.27 | mm | 0.145 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.885 | mm | 0.0395 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 69.826 | mm | 0.279 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.379 | mm | 0.142 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: d11 is printed as 19.000. With 1.9000 both printed focal lengths and both
  printed back focal lengths fB follow.
