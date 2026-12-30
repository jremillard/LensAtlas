# Zoom lens, 13 elements, 4.74 to 46.36 mm, f/2.06 to 3.5

- lens: US8238037B2/example-5
- source: US8238037B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.74 to 46.36
- f_number: 2.06 to 3.5
- half_field_deg: 37.22 to 4.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus having zoom lens". It
has 13 elements and 2 aspheric surfaces. The focal length is 4.74 to 46.36 mm at f/2.06 to 3.5, with
a half field of 37.22 to 4.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.075 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4.74 | 2.06 | 37.22 | 0.66 | 15.25 | 3.68 | 3.23 |
| 2 | 19.6 | 3.27 | 10.41 | 14.25 | 2.78 | 2.69 | 7.35 |
| 3 | 46.36 | 3.5 | 4.44 | 19.65 | 1.29 | 13.67 | 2.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.659 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 23.546 | 3.9 | 1.59319 / 67.9 | element 2 |
| 3 | 159.156 | 0.15 | air |  |
| 4 | 20.614 | 2.92 | 1.713 / 53.9 | element 3 |
| 5 | 51.116 | d5 | air |  |
| 6 | 36.111 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 7.101 | 1.76 | air |  |
| 8 | 15.438 | 0.55 | 1.883 / 40.8 | element 5 |
| 9 | 7.132 | 2.9 | air |  |
| 10 | -14.39 | 0.55 | 1.6968 / 55.5 | element 6 |
| 11 | -165.778 | 0.09 | air |  |
| 12 | 16.751 | 1.39 | 1.92286 / 18.9 | element 7 |
| 13 | -519.915 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 8.074 | 1.63 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -1504.407 | 0.22 | air | asphere |
| 17 | 12.968 | 1.7 | 1.65844 / 50.9 | element 9 |
| 18 | -43.937 | 1.04 | air |  |
| 19 | 12.9 | 0.6 | 1.84666 / 23.9 | element 10 |
| 20 | 3.757 | 1.62 | 1.58144 / 40.8 | element 11 |
| 21 | 5.838 | d21 | air |  |
| 22 | 11.766 | 2.51 | 1.804 / 46.6 | element 12 |
| 23 | -18.223 | 0.6 | 1.84666 / 23.9 | element 13 |
| 24 | 331.96 | d24 | air |  |
| 25 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.570826 | -2.07321E-04 | 1.70493E-06 | -2.62012E-07 | -8.12818E-09 |
| 16 | 107092 | 9.23547E-05 | 3.99186E-06 | -5.54505E-07 | 2.19557E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.74 | mm | 0.019 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.76 | mm | 0.019 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 19.6 | mm | 0.0784 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.88 | mm | 0.0355 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 46.36 | mm | 0.185 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.06 | mm | 0.0232 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 4.0963). The
  patent means something else, or the number was misread.
