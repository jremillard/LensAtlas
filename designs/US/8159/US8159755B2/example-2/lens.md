# Zoom lens, 8 elements, 4.8 to 23.06 mm, f/3.4 to 6

- lens: US8159755B2/example-2
- source: US8159755B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 23.06
- f_number: 3.4 to 6
- half_field_deg: 88.06 to 8.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 7 aspheric surfaces. The focal length is 4.8 to 23.06 mm at f/3.4 to 6,
with a half field of 88.06 to 8.99 degrees. The table gives 3 positions.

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
| 1 | 4.8 | 3.4 | 88.06 | 15.98 | 2.22 | 2.78 |
| 2 | 10.6 | 5.33 | 19.64 | 5.04 | 7.76 | 2.92 |
| 3 | 23.06 | 6 | 8.995 | 0.15 | 19.97 | 3.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.034 | 0.85 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 6.583 | 1.3 | air | asphere |
| 3 | 11.529 | 1.8 | 2.0018 / 19.3 | element 2 |
| 4 | 43.415 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 4.798 | 1.8 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -73.591 | 0.1 | air | asphere |
| 8 | 42.296 | 1.4 | 2.00069 / 25.46 | element 4 |
| 9 | 3.797 | 0.4 | air |  |
| 10 | 5.771 | 1.3 | 1.497 / 81.54 | element 5 |
| 11 | -17.361 | 0.5 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | -179.881 | 0.6 | 1.883 / 40.76 | element 6 |
| 14 | 11 | 2.3 | 1.73077 / 40.5 | element 7 |
| 15 | -10.908 | d15 | air | asphere |
| 16 | -9.8 | 0.85 | 1.5254 / 56 | element 8, asphere |
| 17 | -30.533 | 0.1 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.29991E-04 | -1.73683E-06 | -5.74375E-09 |
| 2 | -0.636 | -1.03611E-06 | 6.07445E-06 | -1.89803E-07 |
| 6 | 0 | -5.56571E-04 | 5.87494E-06 | -2.89756E-06 |
| 7 | 0 | 2.84429E-04 | 2.16646E-06 | -1.8919E-06 |
| 15 | 0 | 1.5E-04 | -3E-06 | 0 |
| 16 | 0 | -3.34054E-04 | -4.65676E-05 | 0 |
| 17 | 0 | 5.35476E-04 | -6.21987E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.63 | mm | 0.00652 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 10.6 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.63 | mm | 0.00652 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.06 | mm | 0.0922 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.63 | mm | 0.0115 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 1.63752). The
  patent means something else, or the number was misread.
