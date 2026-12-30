# Miniature camera lens, 6 elements, 6.927 mm

- lens: US10989901B2/example-1
- source: US10989901B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.927
- half_field_deg: 21.715
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 6 elements and 12 aspheric surfaces. The focal length is 6.927 mm, with a half field
of 21.715 degrees.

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
- Half field: 21.715 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.463946731 | 0.964935 | 1.536 / 55.650 | element 1, asphere |
| 2 | -8.646866285 | 0.025 | air | asphere |
| 3 | 959.5448645 | 0.24 | 1.667 / 20.353 | element 2, asphere |
| 4 | 3.382933555 | 0.529162 | air | asphere |
| 5 | 19.42810857 | 0.24 | 1.546 / 56.114 | element 3, asphere |
| 6 | 2.120926683 | 0.09822 | air | asphere |
| 7 | 5.182858293 | 0.304685 | 1.667 / 20.353 | element 4, asphere |
| 8 | 5.674158832 | 1.456298 | air | asphere |
| 9 | -2.264152779 | 0.4 | 1.536 / 55.650 | element 5, asphere |
| 10 | -13.32304852 | 0.025 | air | asphere |
| 11 | -21.29550925 | 0.6117 | 1.667 / 20.353 | element 6, asphere |
| 12 | -4.210032884 | 0.025 | air | asphere |
| 13 | infinity | 0.21 | 1.518 / 64.197 | filter or cover glass |
| 14 | infinity | 0.670179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.133989384 | 1.09E-24 | -4.27E-36 | 1E-47 | -1.35E-59 | 1.03E-71 | -4.13E-84 | 6.79E-97 |
| 2 | 0.998344246 | 2.8863778E-02 | 7.08E-05 | -1.24E-03 | 2.47E-04 | -2.28E-05 | 1.05E-06 | -1.92E-08 |
| 3 | 0.297909075 | 2.0509933E-02 | -3.00168E-03 | 7.410129E-03 | -4.790544E-03 | 1.506562E-03 | -2.85241E-04 | 2.37E-05 |
| 4 | 0.509997595 | 1.9630518E-02 | 3.8792531E-02 | -1.98724478E-01 | 4.35476904E-01 | -4.91780491E-01 | 2.68401617E-01 | -5.3983113E-02 |
| 5 | -6.685547374 | 5.5022581E-02 | -2.87790834E-01 | 6.93412766E-01 | -1.004707565E+00 | 6.93934244E-01 | -2.19209737E-01 | 2.6051365E-02 |
| 6 | 0.87805276 | -2.306423E-02 | -1.37E-01 | 2.5E-01 | -1.49E-01 | 4.23E-02 | -5.89E-03 | 3.24E-04 |
| 7 | 0.999999858 | -9.512504E-02 | -9.512505E-02 | 5.0439683E-02 | -6.7098204E-02 | 6.0515193E-02 | -2.1416941E-02 | 2.587362E-03 |
| 8 | 4.73488621 | -1.05E-19 | 2.44E-30 | -3.58E-41 | 3.27E-52 | -1.81E-63 | 5.54E-75 | -7.14E-87 |
| 9 | -11.96617843 | -1.66954516E-01 | 1.12622988E-01 | -2.8457272E-02 | 2.553083E-03 | 2.1226E-04 | -5.37E-05 | 2.6E-06 |
| 10 | -27.08377426 | -9.7017719E-02 | 3.5075267E-02 | -8.279172E-03 | 1.145081E-03 | -8.67E-05 | 3.28E-06 | -4.84E-08 |
| 11 | 97.99999914 | -7.3E-17 | 5.98E-24 | -1.98E-31 | 2.98E-39 | -2.07E-47 | 6.58E-56 | -7.79E-65 |
| 12 | -4.588713472 | -1.78E-45 | 2.94E-67 | -1.33E-89 | 3.14E-112 | -4E-135 | 2.59E-158 | -6.67E-182 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.927 | mm | 0.0277 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
