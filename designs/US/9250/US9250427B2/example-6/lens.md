# Zoom lens, 17 elements, 10 to 12.88 mm, f/1.9 to 2.1

- lens: US9250427B2/example-6
- source: US9250427B2
- example: Example 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 10 to 12.88
- f_number: 1.9 to 2.1
- half_field_deg: 44.8 to 37.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection lens and projection display
apparatus". It has 17 elements and 3 aspheric surfaces. The focal length is 10 to 12.88 mm at f/1.9
to 2.1, with a half field of 44.8 to 37.8 degrees. The table gives 6 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d6 | d8 | d10 | d14 | d17 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 10 | 1.9 | 44.8 | infinity | 9.0553 | 7.0537 | 14.3038 | 19.0319 | 10.2087 | 1.5131 | -0.000334 |
| 2 | 13 | 2.1 | 37.6 | infinity | 9.0553 | 7.0537 | 4.3023 | 26.9289 | 1.8907 | 11.9356 | 0.000174 |
| 3 | 9.96 | 1.9 | 44.9 | 1300 | 8.1053 | 9.2478 | 13.2858 | 19.0319 | 10.2087 | 1.5131 | -0.000336 |
| 4 | 12.95 | 2.1 | 37.7 | 1300 | 8.1053 | 9.2478 | 3.2843 | 26.9289 | 1.8907 | 11.9356 | 0.000172 |
| 5 | 9.9 | 1.9 | 45 | 480 | 6.8553 | 12.0299 | 12.1118 | 19.0319 | 10.2087 | 1.5131 | -0.000356 |
| 6 | 12.88 | 2.1 | 37.8 | 480 | 6.8553 | 12.0299 | 2.1103 | 26.9289 | 1.8907 | 11.9356 | 0.000138 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.6177 | 5.2981 | 1.491 / 57.58 | element 1, asphere |
| 2 | -66.4357 | 9.8015 | air | asphere |
| 3 | 109.1591 | 2.0436 | 1.63854 / 55.38 | element 2 |
| 4 | 20.4168 | 12.057 | air |  |
| 5 | -35.9534 | 1.5894 | 1.801 / 34.97 | element 3 |
| 6 | 53.8519 | d6 | air |  |
| 7 | -168.4445 | 2.9594 | 1.63854 / 55.38 | element 4 |
| 8 | -64.5642 | d8 | air |  |
| 9 | -38.0856 | 3.4816 | 1.51633 / 64.14 | element 5 |
| 10 | -30.4579 | d10 | air |  |
| 11 | 217.0744 | 5.0029 | 1.7725 / 49.6 | element 6 |
| 12 | -101.076 | 0.2271 | air |  |
| 13 | 37.28 | 6.002 | 1.744 / 44.78 | element 7 |
| 14 | 197.1748 | d14 | air |  |
| 15 | -227.7873 | 0.9915 | 1.7725 / 49.6 | element 8 |
| 16 | 20.5151 | 3.0124 | 1.51633 / 64.14 | element 9 |
| 17 | infinity | d17 | air |  |
| 18 | 85.6933 | 0.3027 | 1.52516 / 53.74 | element 10, asphere |
| 19 | 85.6933 | 1.7408 | 1.58144 / 40.75 | element 11 |
| 20 | 36.9182 | 1.1126 | air |  |
| 21 | 63.4716 | 6.3729 | 1.497 / 81.54 | element 12 |
| 22 | -11.3501 | 1.1353 | 1.834 / 37.16 | element 13 |
| 23 | -76.4976 | 1.1504 | air |  |
| 24 | 178.1314 | 1.2943 | 1.804 / 46.58 | element 14 |
| 25 | 33.3486 | 6.3199 | 1.48749 / 70.23 | element 15 |
| 26 | -33.3486 | 0.5449 | air |  |
| 27 | 352.6566 | 4.6548 | 1.497 / 81.54 | element 16 |
| 28 | -31.6839 | d28 | air |  |
| 29 | 49.5782 | 4.8743 | 1.63854 / 55.38 | element 17 |
| 30 | -77.3962 | 10.045 | air |  |
| 31 | infinity | 24.447 | 1.51633 / 64.14 |  |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.9949739502 | 1.6205349E-04 | 5.0344494E-05 | -2.0200306E-06 | 1.1806986E-08 | 9.5330638E-10 | -1.4193559E-11 | -2.31695E-13 |
| 2 | -11.158003 | 2.1317353E-04 | 3.1066395E-05 | -1.0631587E-06 | 1.923734E-09 | 1.5638078E-10 | -2.4445163E-12 | 1.4951022E-13 |
| 18 | 0 | 0 | 1.9123071E-05 | 0 | 6.5199965E-08 | 0 | 9.2214689E-10 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|---|
| 1 | 2.9141843E-15 | 9.5518919E-17 | -1.0955269E-18 | 6.7460798E-23 | -8.7008592E-24 | -1.2550364E-25 |
| 2 | 9.1955347E-17 | -9.3236911E-17 | 7.1487544E-19 | -2.7372331E-22 | -2.9133372E-24 | 1.4236516E-24 |
| 18 | 2.0039591E-12 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 9.96 | mm | 0.0398 | printed | TABLE-US-00016 or the text next to it |
| f_4 | focal length | position 4 | 12.95 | mm | 0.0518 | printed | TABLE-US-00016 or the text next to it |
| f_5 | focal length | position 5 | 9.9 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_6 | focal length | position 6 | 12.88 | mm | 0.0515 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, distance
  to the image, object distance.
- Positions 1-2 are for projection distance infinity, 3-4 for 1300 and 5-6 for 480 (projection
  distance taken from surface 1, in the units normalized to f = 10).
