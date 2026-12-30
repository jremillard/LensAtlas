# Zoom lens, 6 elements, 6.38 to 18.19 mm, f/2.85 to 5.31

- lens: US7453651B2/embodiment-17
- source: US7453651B2
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.38 to 18.19
- f_number: 2.85 to 5.31
- half_field_deg: 36.88 to 14.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 6 elements and 6 aspheric surfaces. The focal length is 6.38 to 18.19 mm at f/2.85 to 5.31, with
a half field of 36.88 to 14.17 degrees. The table gives 3 positions.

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
| 1 | 6.38 | 2.85 | 36.88 | 15.34 | 9.26 | 0.37 | 0.494888 |
| 2 | 10.77 | 3.77 | 23.145 | 6.92 | 10.54 | 2.82 | 0.498727 |
| 3 | 18.19 | 5.31 | 14.17 | 1.85 | 12.81 | 6.5 | 0.515862 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.191 | 0.72 | 1.8061 / 40.73 | element 1, asphere |
| 2 | 5.444 | 2.89 | air | asphere |
| 3 | 10.422 | 1.27 | 1.94595 / 17.98 | element 2 |
| 4 | 16.946 | d4 | air |  |
| 5 | 7.04 | 1.81 | 1.5254 / 70.4 | element 3, asphere |
| 6 | -8.786 | 1.69 | air | asphere |
| 7 | -16.277 | 0.62 | 2.0033 / 28.27 | element 4 |
| 8 | 14.256 | 1.22 | air |  |
| 9 | -148.022 | 1.28 | 1.51742 / 52.16 | element 5 |
| 10 | -5.866 | d10 | air |  |
| 11 | -36.746 | 1.12 | 1.5247 / 56.24 | element 6, asphere |
| 12 | 42.022 | d12 | air | asphere |
| 13 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 14 | infinity | 0.64 | air |  |
| 15 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 2.17189E-04 | -2.98032E-05 | 1.48353E-06 | -3.40461E-08 | 3.02907E-10 |
| 2 | 0 | -2.07586E-04 | -4.33996E-05 | 5.25203E-07 | 3.32246E-08 | -1.94333E-09 |
| 5 | 0 | -5.28573E-04 | -1.33398E-05 | 2.7591E-07 | 0 | 0 |
| 6 | 0 | 8.55888E-04 | -1.76624E-05 | 6.79592E-07 | 0 | 0 |
| 11 | 0 | -3.32411E-03 | -3.52006E-04 | 4.66226E-05 | -2.64394E-06 | 3.32286E-08 |
| 12 | 0 | -3.56302E-03 | -1.47838E-04 | 2.30901E-05 | -1.23575E-06 | 1.93601E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.38 | mm | 0.0255 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 10.77 | mm | 0.0431 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 18.19 | mm | 0.0728 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the third lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 5, the front of that element.
