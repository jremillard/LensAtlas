# Zoom lens, 6 elements, 6.19 to 17.64 mm, f/2.85 to 5.51

- lens: US7453651B2/embodiment-12
- source: US7453651B2
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.19 to 17.64
- f_number: 2.85 to 5.51
- half_field_deg: 37.18 to 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 6.19 to 17.64 mm at f/2.85 to 5.51, with
a half field of 37.18 to 14.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.19 | 2.85 | 37.18 | 11.16 | 8.21 | 0.56 | 0.486722 |
| 2 | 10.44 | 3.85 | 24.005 | 5.33 | 9.8 | 2.55 | 0.495298 |
| 3 | 17.64 | 5.51 | 14.945 | 1.78 | 12.36 | 5.54 | 0.496355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.016 | 0.72 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 4.806 | 1.93 | air | asphere |
| 3 | 8.46 | 1.22 | 1.94595 / 17.98 | element 2 |
| 4 | 13.072 | d4 | air |  |
| 5 | 7.706 | 1.64 | 1.5924 / 68.3 | element 3, asphere |
| 6 | -7.637 | 1.28 | air | asphere |
| 7 | -10.719 | 0.76 | 2.0816 / 30.38 | element 4 |
| 8 | 29.095 | 1.08 | air |  |
| 9 | -453.821 | 1.33 | 1.5168 / 64.2 | element 5 |
| 10 | -5.389 | d10 | air |  |
| 11 | -35.792 | 1.2 | 1.5247 / 56.24 | element 6, asphere |
| 12 | 15.795 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 7.82797E-04 | -7.18976E-05 | 3.22348E-06 | -7.59471E-08 | 7.7769E-10 |
| 2 | 0 | 1.90536E-04 | -8.43473E-05 | -6.10606E-07 | 1.61082E-07 | -7.00566E-09 |
| 5 | 0 | -7.06187E-04 | -3.16002E-05 | 8.55596E-07 | 0 | 0 |
| 6 | 0 | 8.56975E-04 | -3.376E-05 | 1.82367E-06 | 0 | 0 |
| 11 | 0 | -9.01811E-03 | -8.70067E-04 | 2.47691E-04 | -2.99488E-05 | 1.23503E-06 |
| 12 | 0 | -1.03986E-02 | 2.39313E-04 | 2.38336E-05 | -3.69932E-06 | 1.31519E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.19 | mm | 0.0248 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 10.44 | mm | 0.0418 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 17.64 | mm | 0.0706 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
