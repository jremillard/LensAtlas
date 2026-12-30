# Zoom lens, 7 elements, 3.98 to 23.02 mm, f/2.49 to 6.67

- lens: US8427758B2/example-4
- source: US8427758B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.98 to 23.02
- f_number: 2.49 to 6.67
- half_field_deg: 50.29 to 9.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 9 aspheric surfaces. The focal length is 3.98 to 23.02 mm at f/2.49 to
6.67, with a half field of 50.29 to 9.32 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.98 | 2.49 | 50.29 | 16.12 | 1.89 | 2 | 3.64 |
| 2 | 10.87 | 4.04 | 18.76 | 4.29 | 4.73 | 7.26 | 3.24 |
| 3 | 23.02 | 6.67 | 9.32 | 0.5 | 10.81 | 10.9 | 0.68 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2618.256 | 0.3 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 4.653 | 1.36 | air | asphere |
| 3 | 8.689 | 2.27 | 1.63493 / 23.9 | element 2, asphere |
| 4 | 26.736 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.425 | 1.96 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 22.645 | 0.3 | 1.68893 / 31.07 | element 4 |
| 8 | 3.903 | 0.47 | air |  |
| 9 | 6.532 | 1.52 | 1.497 / 81.54 | element 5, asphere |
| 10 | -11.296 | d10 | air | asphere |
| 11 | 30 | 0.5 | 1.53071 / 55.69 | element 6 |
| 12 | 8.343 | d12 | air | asphere |
| 13 | -40 | 1.7 | 1.53071 / 55.69 | element 7 |
| 14 | -6.63 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.85469E-05 | -7.75018E-06 | 1.11878E-07 | -4.81268E-10 |
| 2 | -0.742 | 4.77485E-04 | -1.4136E-05 | -1.36444E-07 | 0 |
| 3 | 0 | 2.82573E-04 | 0 | 0 | 0 |
| 4 | 0 | -1.03469E-04 | 4.44622E-06 | -5.59528E-07 | 1.38238E-08 |
| 6 | -0.387 | 1.99356E-04 | -8.98759E-06 | 5.09602E-07 | 0 |
| 9 | -1.004 | -9.43803E-04 | 5.55426E-05 | 0 | 0 |
| 10 | 0 | -4.68722E-04 | 3.65876E-05 | -1.55716E-06 | 0 |
| 12 | 0 | 7.98098E-04 | -2.02486E-05 | 0 | 0 |
| 14 | 0 | 1.03338E-03 | -2.07608E-05 | 6.17717E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.98 | mm | 0.0159 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.04 | mm | 0.0202 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.29 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 10.87 | mm | 0.0435 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.63 | mm | 0.0185 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 23.02 | mm | 0.0921 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.08 | mm | 0.0115 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 2.11828). The
  calculated focus lies 0.05 mm from the printed one at the longest focal length, a small defocus.
