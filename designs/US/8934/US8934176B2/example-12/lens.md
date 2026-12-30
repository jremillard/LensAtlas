# Zoom lens, 10 elements, 10.3 to 29.1 mm, f/3.64 to 5.86

- lens: US8934176B2/example-12
- source: US8934176B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.3 to 29.1
- f_number: 3.64 to 5.86
- half_field_deg: 39.41 to 15.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 10.3
to 29.1 mm at f/3.64 to 5.86, with a half field of 39.41 to 15.35 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d19 |
|---|---|---|---|---|---|
| 1 | 10.3 | 3.64 | 39.415 | 23.7984 | 20.021362 |
| 2 | 18.75 | 4.59 | 23.255 | 7.8948 | 29.36059 |
| 3 | 29.1 | 5.86 | 15.345 | 1 | 40.94353 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 1.8 | 1.77377 / 47.17 | element 1 |
| 2 | 8.2 | 5.44 | air | asphere |
| 3 | 195.9606 | 0.8 | 1.755 / 52.32 | element 2 |
| 4 | 27.4972 | 1.32 | air |  |
| 5 | 16.4792 | 2.39 | 1.84666 / 23.78 | element 3 |
| 6 | 33.0474 | d6 | air |  |
| 7 | 48.1225 | 0.8 | 1.8081 / 22.76 | element 4 |
| 8 | 29.9061 | 1.89 | 1.6516 / 58.55 | element 5 |
| 9 | -48.2389 | 2.96 | air |  |
| 10 | 9.6847 | 1.93 | 1.603 / 65.44 | element 6 |
| 11 | 26.0017 | 1 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | -34215.152 | 0.8 | 1.8208 / 42.71 | element 7 |
| 14 | 16.7358 | 1.76 | air | asphere |
| 15 | 20.3058 | 1.72 | 1.497 / 81.54 | element 8 |
| 16 | -90.6802 | 0.8 | 1.834 / 37.16 | element 9 |
| 17 | 17.5527 | 0.44 | air |  |
| 18 | 12.3817 | 2.16 | 1.6691 / 55.42 | element 10 |
| 19 | -74.1839 | d19 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3871 | 1.9233E-05 | 1.447E-07 | 1.3914E-09 | 1.595E-12 |
| 14 | -0.8635 | -3.4023E-05 | 1.6026E-06 | -2.1064E-07 | 7.1553E-09 |
| 19 | -9.5088 | 2.4559E-04 | 2.7667E-06 | -3.1696E-08 | 4.6513E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.3 | mm | 0.051 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 29.1 | mm | 0.116 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 29.3745). The
  patent means something else, or the number was misread.
