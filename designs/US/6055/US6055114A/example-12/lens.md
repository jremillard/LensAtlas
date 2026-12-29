# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88

- lens: US6055114A/example-12
- source: US6055114A
- example: Example 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.88
- half_field_deg: 38.2 to 6.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.88, with a half field of 38.2 to 6.17
degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.88 | 38.2 | 1.2 | 6.3168 | 48.6945 | 39.3624 | 4.1192 | 37.998812 |
| 2 | 70 | 2.88 | 16.655 | 21.3652 | 10.3779 | 24.4182 | 9.9075 | 17.6429 | 53.931834 |
| 3 | 140 | 2.88 | 8.54 | 35.1808 | 10.9779 | 10.0532 | 2.1357 | 10.0228 | 69.325346 |
| 4 | 194 | 2.88 | 6.165 | 40.1525 | 14.2604 | 1.75 | 1.6 | 3.4848 | 76.40053 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.3739 | 1.5 | 1.92286 / 20.88 | element 1 |
| 2 | 76.4298 | 1 | air |  |
| 3 | 77.6169 | 11.25 | 1.59318 / 67.87 | element 2 |
| 4 | -758.9875 | 0.1 | air |  |
| 5 | 68.2287 | 7.2 | 1.7433 / 49.23 | element 3 |
| 6 | 261.7709 | d6 | air |  |
| 7 | 766.3932 | 1.2 | 1.81474 / 37.03 | element 4, asphere |
| 8 | 32.5037 | 7.7 | air |  |
| 9 | -127.6918 | 0.9 | 1.8042 / 46.51 | element 5 |
| 10 | 37.3748 | 5.5 | 1.92286 / 20.88 | element 6 |
| 11 | -723.9893 | d11 | air |  |
| 12 | -49.1806 | 1 | 1.7433 / 49.23 | element 7 |
| 13 | 100.7266 | 2.55 | 1.92286 / 20.88 | element 8 |
| 14 | 1613.098 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 937.6925 | 3.35 | 1.62041 / 60.35 | element 9 |
| 17 | -88.4816 | 0.1 | air |  |
| 18 | 50.2171 | 9.8 | 1.49782 / 82.52 | element 10 |
| 19 | -50.5734 | 1 | 1.834 / 37.35 | element 11 |
| 20 | -4649.7697 | d20 | air |  |
| 21 | 89.6907 | 5.7 | 1.72 / 50.35 | element 12, asphere |
| 22 | -115.3692 | 5.35 | air |  |
| 23 | 71.8816 | 12 | 1.59318 / 67.87 | element 13 |
| 24 | -50.3051 | 0.1 | air |  |
| 25 | -104.4284 | 4 | 1.834 / 37.35 | element 14 |
| 26 | 34.2193 | d26 | air |  |
| 27 | 127.2351 | 4.85 | 1.717 / 47.99 | element 15 |
| 28 | -74.6444 | 3 | air |  |
| 29 | -45.5316 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -72.1972 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -10 | 8.4027E-07 | -3.691E-10 | 8.1779E-13 | -5.1312E-16 |
| 21 | 0.4956 | -2.9113E-06 | -1.4238E-09 | 7.2661E-13 | -3.7414E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.998 | mm | 0.152 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.9298 | mm | 0.216 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.3209 | mm | 0.277 | printed | lens table of Example 12 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | lens table of Example 12 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 76.3935 | mm | 0.306 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- In the table of aspheres the patent prints "r" in place of the conical coefficient kappa; the
  value is taken as kappa = 1 + K.
