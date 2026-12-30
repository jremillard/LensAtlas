# Projection zoom lens, 19 elements, 7.5 to 7.54 mm, f/1.95

- lens: US10473902B2/example-4
- source: US10473902B2
- example: Example 4, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 7.5 to 7.54
- f_number: 1.95
- half_field_deg: 68 to 68.23
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection system and projection-type image
display apparatus". It has 19 elements with 6 aspheric surfaces. The focal length is 7.5 to 7.54 mm
at f/1.95, with a half field of 68 to 68.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 1.95 | 68 | 14.141 | 27.024 | 30.2 | 900 |
| 2 | 7.47 | 1.95 | 67.8 | 14.437 | 27.133 | 29.795 | 600 |
| 3 | 7.54 | 1.95 | 68.23 | 13.778 | 26.881 | 30.706 | 3000 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.161 | 5.5 | 1.5094 / 56.6 | asphere |
| 2 | 109.733 | d2 | air | asphere |
| 3 | 79.94 | 3.5 | 1.83481 / 42.73 |  |
| 4 | 25.736 | 12.019 | air |  |
| 5 | 49.643 | 3.2 | 1.83481 / 42.73 |  |
| 6 | 26.264 | d6 | air |  |
| 7 | -27.526 | 3.2 | 1.83481 / 42.73 |  |
| 8 | -126.895 | 7.182 | air |  |
| 9 | -78.505 | 10.72 | 1.85478 / 24.8 |  |
| 10 | -40.792 | 0.2 | air |  |
| 11 | 138.567 | 9.28 | 1.7725 / 49.6 |  |
| 12 | -104.935 | d12 | air |  |
| 13 | infinity | 30.05 | air | stop |
| 14 | 38.262 | 9.22 | 1.497 / 81.54 |  |
| 15 | -176.384 | 3.616 | air |  |
| 16 | 74.085 | 1.83 | 1.80518 / 25.42 |  |
| 17 | 28.764 | 1.268 | air |  |
| 18 | 30.423 | 13.95 | 1.437 / 95.1 |  |
| 19 | -30.869 | 1.4 | 1.90366 / 31.32 |  |
| 20 | 44.674 | 23.146 | 1.437 / 95.1 |  |
| 21 | -40.694 | 15.371 | air |  |
| 22 | infinity | 5.454 | air | second stop |
| 23 | 263.035 | 12 | 1.58573 / 59.7 | asphere |
| 24 | -62.45 | 78.11 | air | asphere |
| 25 | 218.2 | 8.53 | 1.92286 / 20.88 |  |
| 26 | -213.87 | 69.77 | air |  |
| 27 | 36.498 | 3.8 | 1.5094 / 56.6 | asphere |
| 28 | 26.569 | 40.938 | air | asphere |
| 29 | 49.75 | 8.28 | 1.43875 / 94.93 |  |
| 30 | -77.05 | 8.806 | air |  |
| 31 | 71.28 | 4.56 | 1.43875 / 94.93 |  |
| 32 | -181.816 | 1.5 | air |  |
| 33 | -74.665 | 1.7 | 1.72825 / 28.46 |  |
| 34 | 47.805 | 1.892 | air |  |
| 35 | 115.729 | 4.08 | 1.8061 / 40.73 |  |
| 36 | -111.922 | 54.808 | air |  |
| 37 | 130.717 | 5.98 | 1.92286 / 20.88 |  |
| 38 | -111.912 | 10 | air |  |
| 39 | infinity | 40 | 1.51633 / 64.14 | plane plate |
| 40 | infinity | 8.793 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -78.46 | 3.01266E-03 | 7.39384E-05 | 1.16636E-06 | -5.17651E-08 | 4.44302E-10 | 4.61146E-12 | -2.37077E-14 | -3.93261E-16 | -2.73498E-18 | -1.87328E-20 | 3.19841E-22 | 9.07337E-24 | 1.34747E-25 | -2.67359E-28 | -3.28912E-30 | -2.63248E-31 | -3.60564E-33 | -4.14378E-35 | -3.68416E-38 |
| 2 | 2 | 7.22734E-03 | 1.94198E-04 | -6.16629E-07 | -4.56501E-08 | -6.03855E-10 | -1.27369E-11 | -1.18936E-13 | -3.43785E-16 | 2.52246E-17 | 9.21791E-19 | 2.32436E-20 | 4.94523E-22 | 8.17439E-24 | 1.03349E-25 | 3.88156E-28 | -2.89196E-29 | -1.50445E-30 | -3.98582E-32 | 0 |
| 23 | 45.632 | 0 | 0 | -2.85145E-07 | 0 | -2.51912E-09 | 0 | -1.6122E-13 | 0 | 3.29195E-16 | 0 | -4.05001E-20 | 0 | -1.59994E-22 | 0 | 1.32231E-26 | 0 | 3.14419E-29 | 0 | 0 |
| 24 | -1.265 | 0 | 0 | 2.43467E-06 | 0 | -3.39171E-09 | 0 | 2.00384E-13 | 0 | 3.28204E-16 | 0 | -8.08418E-20 | 0 | -1.59605E-22 | 0 | -1.61561E-26 | 0 | 3.24131E-29 | 0 | 0 |
| 27 | -1.119 | 0 | 0 | 1.40148E-05 | 0 | -7.6365E-09 | 0 | 8.4982E-12 | 0 | 1.81215E-15 | 0 | -1.10419E-18 | 0 | 2.34426E-22 | 0 | -4.79633E-24 | 0 | -1.34761E-28 | 0 | 0 |
| 28 | -0.221 | 0 | 0 | 1.1663E-05 | 0 | -8.01571E-09 | 0 | 4.47664E-12 | 0 | 1.14718E-14 | 0 | 2.25357E-19 | 0 | 1.31341E-21 | 0 | -4.00975E-23 | 0 | 1.95307E-26 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.075 | printed | Table 13 |
| f_2 | focal length | position 2 | 7.47 | mm | 0.0747 | printed | Table 13 |
| f_3 | focal length | position 3 | 7.54 | mm | 0.0754 | printed | Table 13 |
| f_rear | focal length of surfaces 25 to the end alone, in air |  | -1250.44 | mm | 5 | printed | text, fU2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the table has two stops, ST1 (surface 13) and ST2 (surface 22). ST1 is the one of example 2.
  With it the traced picture is sharp up to the edge; if the middle rays of each beam had to cross
  the axis at ST2, no light from the outer part of the display would come through.
- The lens makes a real image of the display inside; the front lenses enlarge it. A usual sign rule
  therefore makes the focal length negative. The patent prints its absolute value.
- Surfaces 1 and 2 have even and odd terms. The table calls the term r^n the "n-th aspheric surface
  coefficient".
- The diameter of the image circle on the display is 37 mm.
- The table prints the glass at surface 35 as 1.834 / 37.34. With it the image lies 1.9 mm too near.
  With 1.8061 / 40.73, the glass of the same lens in example 2, the image distance (within 0.01 mm),
  the focal length and the focal length of the rear group (-1250.44 mm, as printed in the text) all
  come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
