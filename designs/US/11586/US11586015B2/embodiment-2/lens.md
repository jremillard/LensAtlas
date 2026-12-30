# Miniature camera lens, 6 elements, 2.92 mm, f/1.76

- lens: US11586015B2/embodiment-2
- source: US11586015B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 1.76
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic device comprising same". It has 6 elements and 11 aspheric surfaces. The focal length is
2.92 mm at f/1.76, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.08 | air | stop |
| 2 | infinity | 0.25 | 1.65038 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 11.871 | 0.025 | air | 2 in the patent, asphere |
| 4 | 1.88 | 0.684 | 1.5441 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | -3.397 | 0.02 | air | 4 in the patent, asphere |
| 6 | 2.229 | 0.235 | 1.65038 / 21.52 | 5 in the patent, element 3, asphere |
| 7 | 1.345 | 0.406 | air | 6 in the patent, asphere |
| 8 | -100 | 0.288 | 1.5348 / 55.71 | 7 in the patent, element 4, asphere |
| 9 | -15.605 | 0.165 | air | 8 in the patent, asphere |
| 10 | -3.529 | 0.545 | 1.5348 / 55.71 | 9 in the patent, element 5 |
| 11 | -0.995 | 0.162 | air | 10 in the patent, asphere |
| 12 | 2.748 | 0.441 | 1.5441 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.755 | 0.343 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -0.16883 | -0.025093 | 1.954894 | -11.310951 | 34.871959 | -63.330397 | 68.101935 | -40.204345 | 10.059709 |
| 3 | 0 | -0.53768 | 2.355644 | -9.120138 | 24.802521 | -45.327891 | 55.533425 | -44.006145 | 20.467785 | -4.235641 |
| 4 | -6.83477 | -0.277018 | 2.207779 | -9.247739 | 24.641059 | -43.721315 | 51.317366 | -38.317001 | 16.456376 | -3.08567 |
| 5 | -60.742668 | 0.094008 | -1.907383 | 7.413528 | -18.556775 | 31.300432 | -34.861801 | 24.368027 | -9.658497 | 1.654932 |
| 6 | -4.028693 | 0.02727 | -1.438045 | 4.326168 | -8.190988 | 12.04587 | -12.826537 | 8.720646 | -3.282724 | 0.513659 |
| 7 | -5.336053 | 0.067509 | -0.069674 | -1.229503 | 5.575564 | -11.461776 | 14.282074 | -11.157295 | 5.002858 | -0.972556 |
| 8 | 225.406284 | -0.074986 | 0.045053 | 0.083256 | -0.467455 | 0.645852 | -0.2647 |  |  |  |
| 9 | 92.639098 | -0.093236 | -0.102438 | 0.80025 | -2.350296 | 4.021298 | -4.424502 | 3.109982 | -1.225687 | 0.2006 |
| 11 | -5.87366 | -0.296708 | 0.583599 | -0.743778 | 0.563065 | -0.107014 | -0.155326 | 0.12594 | -0.038495 | 0.004431 |
| 12 | 0.374685 | -0.439902 | 0.426314 | -0.374229 | 0.241175 | -0.102357 | 0.028256 | -0.004959 | 0.000505 | -2.3e-05 |
| 13 | -4.326594 | -0.168163 | 0.134445 | -0.079281 | 0.031353 | -0.008142 | 0.001342 | -0.000133 | 7e-06 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.08 in front of the first lens
  surface. It is surface 1 here, so every lens surface has a number that is higher by one than in
  the patent.
