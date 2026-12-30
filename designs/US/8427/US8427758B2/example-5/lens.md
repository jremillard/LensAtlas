# Zoom lens, 7 elements, 4.1 to 23.7 mm, f/2.52 to 6.73

- lens: US8427758B2/example-5
- source: US8427758B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.1 to 23.7
- f_number: 2.52 to 6.73
- half_field_deg: 49.26 to 9.09
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 7 elements and 8 aspheric surfaces. The focal length is 4.1 to 23.7 mm at f/2.52 to
6.73, with a half field of 49.26 to 9.09 degrees. The table gives 3 positions.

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
| 1 | 4.1 | 2.52 | 49.255 | 16.99 | 1.74 | 2.48 | 3.77 |
| 2 | 11.2 | 4.03 | 18.25 | 4.31 | 5.82 | 6.64 | 3.1 |
| 3 | 23.7 | 6.73 | 9.09 | 0.5 | 12.81 | 10.09 | 0.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.985 | 0.45 | 1.7432 / 49.34 | element 1, asphere |
| 2 | 5.175 | 1.3 | air | asphere |
| 3 | 11.586 | 2 | 1.63493 / 23.9 | element 2 |
| 4 | 389.892 | d4 | air | asphere |
| 5 | infinity | 0.1 | air | stop |
| 6 | 4.755 | 1.99 | 1.7432 / 49.34 | element 3, asphere |
| 7 | 54.818 | 0.35 | 1.68893 / 31.07 | element 4 |
| 8 | 4.194 | 0.47 | air |  |
| 9 | 6.642 | 1.9 | 1.497 / 81.54 | element 5, asphere |
| 10 | -13.548 | d10 | air | asphere |
| 11 | 13.288 | 0.5 | 1.53071 / 55.69 | element 6 |
| 12 | 6.628 | d12 | air | asphere |
| 13 | -41.749 | 1.8 | 1.53071 / 55.69 | element 7 |
| 14 | -6.757 | d14 | air | asphere |
| 15 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 9.87561E-05 | -8.26858E-06 | 1.28195E-07 | -6.35E-10 |
| 2 | -0.762 | 3.84815E-04 | -1.0652E-05 | -9.12385E-08 | 0 |
| 4 | 0 | -5.82024E-05 | 1.30871E-06 | -4.04389E-07 | 1.02861E-08 |
| 6 | -0.395 | 2.07144E-04 | -7.90379E-06 | 5.78208E-07 | 0 |
| 9 | -0.674 | -7.57817E-04 | 5.60996E-05 | 0 | 0 |
| 10 | 0 | -1.40025E-04 | 3.26707E-05 | 7.86476E-07 | 0 |
| 12 | 0 | 6.27334E-04 | -1.10246E-05 | 0 | 0 |
| 14 | 0 | 9.38294E-04 | -1.85385E-05 | 4.66428E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.16 | mm | 0.0206 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 49.255 deg, position 1 | 3.84 | mm | 0.0768 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 11.2 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.7 | mm | 0.0948 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.56 | mm | 0.0118 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 3.22184). The
  patent means something else, or the number was misread.
