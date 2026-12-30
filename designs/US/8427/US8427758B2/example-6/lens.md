# Zoom lens, 7 elements, 3.96 to 22.89 mm, f/2.44 to 6.64

- lens: US8427758B2/example-6
- source: US8427758B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.96 to 22.89
- f_number: 2.44 to 6.64
- half_field_deg: 50.38 to 9.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 8 aspheric surfaces. The focal length is 3.96 to 22.89 mm at f/2.44 to
6.64, with a half field of 50.38 to 9.43 degrees. The table gives 3 positions.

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
| 1 | 3.96 | 2.44 | 50.38 | 17.31 | 1.5 | 2 | 4.03 |
| 2 | 10.81 | 3.92 | 18.955 | 4.24 | 8.95 | 3.28 | 2.85 |
| 3 | 22.89 | 6.64 | 9.425 | 0.5 | 18.26 | 5.98 | 0.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.884 | 0.3 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 5.098 | 1.35 | air | asphere |
| 3 | 10.332 | 2.34 | 1.63493 / 23.9 | element 2 |
| 4 | 88.836 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.443 | 2 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 86.345 | 0.3 | 1.68893 / 31.07 | element 4 |
| 8 | 3.982 | 0.5 | air |  |
| 9 | 7.527 | 1.8 | 1.497 / 81.54 | element 5, asphere |
| 10 | -17.569 | d10 | air | asphere |
| 11 | 40 | 0.5 | 1.53071 / 55.69 | element 6 |
| 12 | 16.4 | d12 | air | asphere |
| 13 | -30 | 1.8 | 1.53071 / 55.69 | element 7 |
| 14 | -6.63 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.741 | 9.67976E-05 | -6.98409E-06 | 1.04787E-07 | -5.4355E-10 |
| 2 | -0.741 | 5.51962E-04 | -1.61587E-05 | -5.4985E-09 | 0 |
| 4 | -0.421 | -6.01998E-05 | 2.02543E-06 | -1.93632E-07 | 4.96129E-09 |
| 6 | -0.421 | 1.62187E-04 | -9.67061E-06 | 1.03945E-06 | 0 |
| 9 | 0.5 | -3.51518E-04 | 1.18876E-04 | 0 | 0 |
| 10 | 0 | 5.29905E-04 | 8.55582E-05 | 5.19543E-06 | 0 |
| 12 | 0 | 6.18582E-04 | -1.1514E-06 | 0 | 0 |
| 14 | 0 | 9.88417E-04 | -2.61011E-05 | 6.83952E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.96 | mm | 0.0158 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.43 | mm | 0.0217 | printed | lens table of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 50.38 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 10.81 | mm | 0.0432 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.25 | mm | 0.017 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 22.89 | mm | 0.0916 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.5 | mm | 0.051 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.1413). The
  patent means something else, or the number was misread.
