# Miniature camera lens, 5 elements, 2.95 mm, f/1.77

- lens: US11586015B2/embodiment-6
- source: US11586015B2
- example: Embodiment 6, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.77
- half_field_deg: 40.15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 5 elements and 11 aspheric surfaces. The focal length is
2.95 mm at f/1.77, with a half field of 40.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | air | stop |
| 2 | infinity | 0.25 | 1.63972 / 23.52 | 1 in the patent, asphere |
| 3 | infinity | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.73 | 0.661 | 1.5448 / 56.05 | 3 in the patent, element 1, asphere |
| 5 | -2.878 | 0.03 | air | 4 in the patent, asphere |
| 6 | 1.879 | 0.23 | 1.66121 / 20.35 | 5 in the patent, element 2, asphere |
| 7 | 1.28 | 0.562 | air | 6 in the patent, asphere |
| 8 | -5.222 | 0.22 | 1.66121 / 20.35 | 7 in the patent, element 3, asphere |
| 9 | -10.211 | 0.044 | air | 8 in the patent, asphere |
| 10 | 63.217 | 0.589 | 1.5448 / 56.05 | 9 in the patent, element 4 |
| 11 | -1.459 | 0.342 | air | 10 in the patent, asphere |
| 12 | 2.853 | 0.35 | 1.5448 / 56.05 | 11 in the patent, element 5, asphere |
| 13 | 0.858 | 0.261 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.47 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.22974829 | 0.466726238 | -2.75688219 | 12.4226585 | -34.6800554 | 60.7942714 | -65.1193675 | 38.8880427 | -9.90480545 |
| 3 | 0 | -0.18139175 | -0.11667028 | 1.03878956 | -1.70861773 | -0.4739675 | 6.85988474 | -11.8278114 | 8.96437302 | -2.61800914 |
| 4 | 0.11626519 | 0.054434461 | -0.29321811 | 0.862015374 | -1.26330714 | -0.10700632 | 3.19189141 | -4.80193208 | 3.07941123 | -0.75079282 |
| 5 | 2.56163299 | 0.169255023 | -1.28256764 | 4.53099266 | -10.1489419 | 14.3712488 | -12.4763027 | 6.10417548 | -1.36483023 | 0.054466804 |
| 6 | 0 | -0.19173143 | -0.8418023 | 3.08510992 | -6.13033755 | 7.8927092 | -5.99305266 | 1.98393826 | 0.235357071 | -0.24288234 |
| 7 | -3.03384606 | -0.17075241 | 0.273159428 | -2.19600717 | 9.93413384 | -24.9101748 | 37.7608005 | -34.4788188 | 17.4247884 | -3.73856342 |
| 8 | -50 | -0.06759512 | 0.025544607 | 0.00572774 | 0.002418923 | 0.029497672 | -0.03234349 |  |  |  |
| 9 | -3.73018328 | -0.07563501 | 0.009664838 | 0.024290162 | 0.015260558 | -0.0095845 | 0.004368229 |  |  |  |
| 11 | -7.13099461 | -0.07586951 | 0.108262381 | 0.050118029 | -0.22086977 | 0.244756876 | -0.12621633 | 0.026849808 | 5.32e-05 | -0.0005641 |
| 12 | 0 | -0.53892445 | 0.467589035 | -0.33715995 | 0.180485171 | -0.05624789 | 0.009359559 | -0.0015246 | 0.000233214 | -2.88e-05 |
| 13 | -4.44150048 | -0.2032617 | 0.146212488 | -0.06709578 | 0.012229226 | 0.004117438 | -0.00304059 | 0.00077082 | -9.31e-05 | 4.46e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.08 in front of the first lens
  surface. It is surface 1 here, so every lens surface has a number that is higher by one than in
  the patent.
- The patent prints A14 of its surface 7 as -0.3234349; -0.03234349 is used here, because only then
  real rays come to a focus. The printed number has one decimal fewer than its neighbors.
