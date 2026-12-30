# Zoom lens, 10 elements, 38.85 to 145.29 mm, f/4.66 to 8.25

- lens: US5675440A/example-7
- source: US5675440A
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.85 to 145.29
- f_number: 4.66 to 8.25
- half_field_deg: 29.07 to 8.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic lens". It has 10 elements and
2 aspheric surfaces. The focal length is 38.85 to 145.29 mm at f/4.66 to 8.25, with a half field of
29.07 to 8.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 38.85 | 4.66 | 29.07 | 4.321 | 2.521 | 21.254 | 6.27596 |
| 2 | 73.92 | 6.15 | 16.29 | 27.233 | 1.731 | 10.269 | 27.087369 |
| 3 | 145.29 | 8.25 | 8.46 | 40.868 | 0.912 | 1.971 | 68.371642 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -51.2344 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | -78.6058 | 0.2 | air |  |
| 3 | 71.48 | 3.791 | 1.54771 / 62.83 | element 2 |
| 4 | -89.2353 | d4 | air |  |
| 5 | -27.6073 | 1.2 | 1.696797 / 55.52 | element 3, asphere |
| 6 | 15.4225 | 2.823 | 1.755502 / 25.07 | element 4 |
| 7 | 753.1154 | d7 | air |  |
| 8 | 21.9395 | 3.146 | 1.48749 / 70.2 | element 5 |
| 9 | -35.444 | 1.2 | 1.84666 / 23.78 | element 6 |
| 10 | 31.8471 | 1.21 | air |  |
| 11 | -32364.8274 | 3.243 | 1.638539 / 55.38 | element 7 |
| 12 | -17.5916 | 0.2 | air |  |
| 13 | 31.7344 | 3.687 | 1.52542 / 55.78 | element 8 |
| 14 | -1565.9432 | d14 | air |  |
| 15 | -53.9331 | 4.1 | 1.784702 / 26.22 | element 9 |
| 16 | -25.9117 | 3.404 | air | asphere |
| 17 | -18.1342 | 2 | 1.7865 / 50 | element 10 |
| 18 | 107.8747 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.22615E-05 | -1.31357E-07 | 5.04914E-10 | -1.41649E-11 |
| 16 | 0 | -1.02453E-05 | -3.72588E-08 | 1.70304E-10 | -4.05411E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.85 | mm | 0.155 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 73.92 | mm | 0.296 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 145.29 | mm | 0.581 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed. A4 =
  -1.02453E-05 on surface 16 would make it sharper.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A4 of surface 16: the patent prints -1.02453e-06. With that number rays don't focus. With
  -1.02453e-05 they do, at all positions, so the printed number is a misprint and -1.02453e-05 is
  used.
