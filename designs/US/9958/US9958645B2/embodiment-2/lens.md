# Miniature camera lens, 6 elements, 3.53 mm, f/2.48

- lens: US9958645B2/embodiment-2
- source: US9958645B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.53
- f_number: 2.48
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.53 mm at f/2.48, with a half field of 42.5 degrees.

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
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.564 | 0.391 | 1.545 / 56.1 | element 1, asphere |
| 2 | 78.281 | -0.02 | air | asphere |
| 3 | infinity | 0.075 | air | stop |
| 4 | 18.203 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.96 | 0.228 | air | asphere |
| 6 | 6.266 | 0.322 | 1.545 / 56.1 | element 3, asphere |
| 7 | 36.976 | 0.37 | air | asphere |
| 8 | -5.438 | 0.3 | 1.583 / 30.2 | element 4, asphere |
| 9 | -83.186 | 0.04 | air | asphere |
| 10 | 2.242 | 0.389 | 1.545 / 56.1 | element 5, asphere |
| 11 | 3.127 | 0.246 | air | asphere |
| 12 | 1.646 | 0.699 | 1.545 / 56.1 | element 6, asphere |
| 13 | 1.395 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.0785 | -1.1918E-02 | -3.4464E-02 | -9.2771E-02 | -2.6483E-01 | 4.2102E-01 | -3.2555E-01 | 0 |
| 2 | 85.421 | -2.582E-01 | 6.163E-01 | -1.2454E+00 | 1.4727E+00 | -1.5247E+00 | 8.4326E-01 | 0 |
| 4 | 90 | -2.3981E-01 | 1.1541E+00 | -2.261E+00 | 3.1711E+00 | -2.8064E+00 | 1.1431E+00 | 0 |
| 5 | 2.9755 | -1.1345E-01 | 6.2592E-01 | -1.1332E+00 | 1.5105E+00 | -1.2453E+00 | 4.5845E-01 | 0 |
| 6 | -89.073 | -1.0505E-01 | -9.6008E-02 | 4.8815E-01 | -1.3705E+00 | 1.8478E+00 | -7.43E-01 | 0 |
| 7 | -62.534 | -1.1132E-01 | 1.2061E-01 | -6.8426E-01 | 1.4338E+00 | -1.7759E+00 | 1.1494E+00 | -1.9169E-01 |
| 8 | 6.1752 | -1.2241E-01 | 6.5707E-01 | -1.3153E+00 | 1.3493E+00 | -8.1369E-01 | 2.0261E-01 | 0 |
| 9 | -6.9513 | -2.1946E-01 | 4.1721E-01 | -3.6929E-01 | 1.5239E-01 | -2.39E-02 | -1.2691E-03 | 5.0553E-04 |
| 10 | -0.2033 | 3.1397E-02 | -2.0519E-01 | 1.9237E-01 | -1.2613E-01 | 5.4157E-02 | -1.2873E-02 | 1.2447E-03 |
| 11 | -31.928 | 2.3391E-01 | -2.9611E-01 | 1.8614E-01 | -7.5545E-02 | 1.9162E-02 | -2.7365E-03 | 1.6592E-04 |
| 12 | -1.5105 | -2.9324E-01 | 1.702E-01 | -7.3522E-02 | 2.0737E-02 | -3.4094E-03 | 2.9683E-04 | -1.0615E-05 |
| 13 | -1.0356 | -2.5211E-01 | 1.2727E-01 | -5.1738E-02 | 1.3225E-02 | -1.9784E-03 | 1.5942E-04 | -5.3393E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.53 | mm | 0.0141 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.57 | mm | 0.0446 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.79 | mm | 0.11 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.99 | mm | 0.0799 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.6 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1140.33 | mm | 9.12 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated -951.656): nearly powerless element (f about -1000
  mm), so rounding of the radii changes its focal length by tens of percent.
