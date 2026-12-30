# Zoom lens, 10 elements, 1 to 3.762 mm, f/2.55 to 5.17

- lens: US6498688B2/example-2
- source: US6498688B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.762
- f_number: 2.55 to 5.17
- half_field_deg: 31.27 to 8.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 1 to 3.762 mm at f/2.55 to 5.17, with a half field of 31.27
to 8.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 1 | 2.55 | 31.27 | 3.09912 | 0.35434 | 0.242594 |
| 2 | 1.942 | 3.44 | 16.18 | 1.22825 | 1.31913 | 0.242905 |
| 3 | 3.762 | 5.17 | 8.34 | 0.26699 | 3.18403 | 0.243879 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1105 | 0.1578 | 1.804 / 46.58 | element 1 |
| 2 | 1.1962 | 0.4368 | air |  |
| 3 | -5.2567 | 0.1335 | 1.53996 / 59.47 | element 2 |
| 4 | 3.0142 | 0.0412 | air |  |
| 5 | 1.886 | 0.2762 | 1.84666 / 23.78 | element 3 |
| 6 | 4.4021 | d6 | air |  |
| 7 | infinity | 0.2184 | air | stop |
| 8 | 1.4413 | 0.3922 | 1.7433 / 49.32 | element 4, asphere |
| 9 | -2.0224 | 0.1092 | 1.80518 / 25.43 | element 5 |
| 10 | -4.547 | 0.0243 | air |  |
| 11 | 1.4603 | 0.3053 | 1.56384 / 60.69 | element 6 |
| 12 | -4.9732 | 0.2849 | 1.801 / 34.96 | element 7 |
| 13 | 0.8323 | 0.0754 | air |  |
| 14 | 1.3632 | 0.1823 | 1.801 / 34.96 | element 8 |
| 15 | 1.1079 | 0.4478 | air |  |
| 16 | 1.6548 | 0.2256 | 1.717 / 47.93 | element 9 |
| 17 | 4.3291 | d17 | air |  |
| 18 | 8.5232 | 0.2427 | 1.58313 / 59.38 | element 10 |
| 19 | -2.816 | 0.1214 | air | asphere |
| 20 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.3007E-02 | -1.14119E-02 | -1.87353E-02 | 2.45463E-02 |
| 19 | 0 | 1.20353E-01 | -1.62829E-01 | 4.58834E-01 | -5.58854E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.242 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.942 | mm | 0.00777 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.242 | mm | 0.006 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 3.762 | mm | 0.015 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.242 | mm | 0.006 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
