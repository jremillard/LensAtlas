# Wide-angle lens, 6 elements, 2.98 mm, f/2

- lens: US8908290B1/embodiment-4
- source: US8908290B1
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2
- half_field_deg: 46.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.98 mm at f/2, with a half field of 46.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.064 | 0.332 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.52 | 0.088 | air | asphere |
| 3 | infinity | 0.031 | air | stop |
| 4 | 1.898 | 0.249 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.058 | 0.133 | air | asphere |
| 6 | 6.029 | 0.63 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.211 | 0.413 | air | asphere |
| 8 | -0.555 | 0.261 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.211 | 0.04 | air | asphere |
| 10 | 1.701 | 0.952 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.941 | 0.041 | air | asphere |
| 12 | 1.232 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.762 | 0.8 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.6431 | -1.6407E-02 | -5.1037E-01 | 2.1956E+00 | -5.0614E+00 | 5.4909E+00 | -2.4536E+00 |
| 2 | 5.5687 | -2.0801E-01 | 2.112E-01 | -2.4951E-01 | -5.1629E-01 | 6.6949E-01 | -3.4243E-01 |
| 4 | -7.4098 | -1.8227E-01 | 3.0807E-01 | -4.1499E-01 | -1.2805E+00 | 3.5978E+00 | -3.1115E+00 |
| 5 | -8.2635 | -1.0216E-01 | -5.8104E-03 | 1.2756E-01 | -8.7987E-01 | 1.2051E+00 | -6.3003E-01 |
| 6 | -8.1777 | -1.1035E-01 | -6.3541E-02 | 2.0024E-01 | -9.3174E-01 | 7.9581E-01 | -1.9019E-01 |
| 7 | 3.2111 | -5.488E-02 | -1.1469E-01 | -1.6503E-01 | 8.2499E-01 | -1.1705E+00 | 5.5937E-01 |
| 8 | -1.3014 | 7.1685E-01 | -3.2577E+00 | 7.2505E+00 | -8.4987E+00 | 5.0713E+00 | -1.1998E+00 |
| 9 | -1.2989 | 1.7133E-01 | -8.2047E-01 | 1.4903E+00 | -1.2113E+00 | 4.6641E-01 | -6.9E-02 |
| 10 | -19.838 | -5.5822E-02 | 1.6607E-02 | -4.2995E-02 | 3.1979E-02 | -1.1343E-02 | 1.4497E-03 |
| 11 | 0.031404 | 1.1127E-01 | -7.6656E-02 | 2.2184E-03 | 1.4271E-02 | -4.6606E-03 | 5.0937E-04 |
| 12 | -4.5648 | -1.8408E-01 | -4.2432E-02 | 6.4817E-02 | -2.1092E-02 | 2.9442E-03 | -1.5409E-04 |
| 13 | -2.4685 | -2.1177E-01 | 9.8369E-02 | -2.7872E-02 | 4.6505E-03 | -4.1997E-04 | 1.5645E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
