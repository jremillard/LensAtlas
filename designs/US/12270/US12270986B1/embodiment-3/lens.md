# Eyepiece, 7 elements, 15.88 mm

- lens: US12270986B1/embodiment-3
- source: US12270986B1
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 7
- surfaces: conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.88
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Shenzhen NED Optics Co., Ltd from the patent "Eyepiece optical system and
head-mounted display device". It has 7 elements with spherical surfaces only. The focal length is
15.88 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4.899303 | 1.820795 / 42.655549 | element 1 |
| 2 | -12.37536 | 0.1 | air | conic |
| 3 | -1692.465 | 5.481465 | 1.755002 / 52.329298 | element 2, conic |
| 4 | -227.6345 | 2.728731 | air | conic |
| 5 | -6.814918 | 1.87498 | 1.808108 / 22.690566 | element 3, conic |
| 6 | 3061.788 | 0.4545765 | air | conic |
| 7 | -131.2307 | 1.687002 | 1.632785 / 23.308235 | element 4, conic |
| 8 | 357.9415 | 0.4729375 | air | conic |
| 9 | 20.37012 | 6.771602 | 1.816001 / 46.56921 | element 5, conic |
| 10 | -100.9181 | 0.450262 | air | conic |
| 11 | 25.46325 | 1.986726 | 1.900696 / 37.053564 | element 6, conic |
| 12 | 55.00985 | 0.5003313 | air | conic |
| 13 | 8.701926 | 6.266303 | 1.772501 / 49.613485 | element 7, conic |
| 14 | 12.94807 | 2.968033 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -4.807878 |
| 3 | 238.1653 |
| 4 | 204.8622 |
| 5 | -3.963813 |
| 6 | -530.5521 |
| 7 | -210.7031 |
| 8 | 598.411 |
| 9 | -1.21986 |
| 10 | 37.82796 |
| 11 | -54.86337 |
| 12 | -598.3214 |
| 13 | -1.405585 |
| 14 | -1.416162 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.88 | mm | 0.0635 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
