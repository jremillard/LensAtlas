# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8159755B2/example-1
- source: US8159755B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 88.04 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 88.04 to 8.99 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 3.4 | 88.04 | 15.96 | 2.19 | 2.82 |
| 2 | 10.5 | 5.3 | 19.82 | 5.13 | 7.66 | 2.93 |
| 3 | 23.06 | 6 | 8.99 | 0.15 | 19.97 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.246 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.661 | 1.3 | air | asphere |
| 3 | 11.588 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 43.65 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 4.807 | 1.8 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -74.147 | 0.1 | air | asphere |
| 8 | 41.412 | 1.4 | 2.00069 / 25.46 | element 4 |
| 9 | 3.802 | 0.4 | air |  |
| 10 | 5.783 | 1.3 | 1.497 / 81.54 | element 5 |
| 11 | -17.482 | 0.5 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | -120.63 | 0.6 | 1.864 / 40.58 | element 6 |
| 14 | 11 | 2.3 | 1.73077 / 40.5 | element 7 |
| 15 | -10.84 | d15 | air | asphere |
| 16 | -9.8 | 0.85 | 1.5254 / 56 | element 8, asphere |
| 17 | -29.256 | 0.1 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.53566E-04 | -2.07621E-06 | -3.88389E-09 |
| 2 | -0.546 | -1.13683E-05 | 5.74739E-06 | -1.99026E-07 |
| 6 | 0 | -5.56687E-04 | 6.21295E-06 | -2.89537E-06 |
| 7 | 0 | 2.81306E-04 | 2.83352E-06 | -1.94223E-06 |
| 15 | 0 | 1.5E-04 | -3E-06 | 0 |
| 16 | 0 | -3.34054E-04 | -4.65676E-05 | 0 |
| 17 | 0 | 5.61769E-04 | -6.17268E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 10.5 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 1.64458). The
  patent means something else, or the number was misread.
