# Zoom lens, 11 elements, 5.07 to 34.27 mm, f/4.6 to 6.05

- lens: US8599491B2/example-2
- source: US8599491B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 34.27
- f_number: 4.6 to 6.05
- half_field_deg: 41.23 to 6.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 11 elements and 5 aspheric surfaces. The focal length is 5.07 to
34.27 mm at f/4.6 to 6.05, with a half field of 41.23 to 6.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 4.6 | 41.23 | 0.31 | 8.69 | 4.36 | 5.3 | 3.39 |
| 2 | 12.88 | 5.62 | 16.3 | 4.71 | 4.28 | 1.42 | 8.66 | 2.98 |
| 3 | 34.27 | 6.05 | 6.26 | 8.71 | 0.3 | 0.44 | 4.22 | 8.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 12.773 | 1.9 | air | asphere |
| 3 | infinity | 8.5 | 1.883 / 40.76 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 47.513 | 1.59 | 1.497 / 81.61 | element 2 |
| 6 | -15.875 | 0.1 | air |  |
| 7 | 14.242 | 1.55 | 1.6516 / 58.55 | element 3 |
| 8 | -43.375 | d8 | air |  |
| 9 | -34.073 | 0.3 | 1.8061 / 40.92 | element 4 |
| 10 | 5.225 | 1.27 | air | asphere |
| 11 | -11.529 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 9.772 | 1.08 | 1.92286 / 18.9 | element 6 |
| 13 | -59.5 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 7.877 | 0.83 | 1.7432 / 49.34 | element 7, asphere |
| 16 | 15.992 | d16 | air |  |
| 17 | 4.468 | 3.5 | 1.497 / 81.61 | element 8, asphere |
| 18 | -12.269 | 0.1 | air |  |
| 19 | 12.491 | 0.5 | 1.84666 / 23.78 | element 9 |
| 20 | 4.991 | d20 | air | asphere |
| 21 | -26.168 | 0.5 | 1.84666 / 23.78 | element 10 |
| 22 | 20.05 | d22 | air |  |
| 23 | 11.138 | 2.59 | 1.52542 / 55.78 | element 11 |
| 24 | -12.189 | 0.3 | air |  |
| 25 | infinity | 1.55 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0.238 | 9.12122E-05 | 0 | 0 |
| 10 | 0 | -5.55094E-04 | -4.10307E-06 | 0 |
| 15 | 0 | -1.96098E-04 | 0 | 0 |
| 17 | -0.714 | 5.5958E-04 | -7.37981E-06 | 0 |
| 20 | 0 | 2.64723E-03 | 1.30494E-04 | 2.02589E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.67 | mm | 0.00668 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.88 | mm | 0.0515 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.68 | mm | 0.014 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 34.27 | mm | 0.137 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.67 | mm | 0.0171 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 1.66911),
  `bf_3` (calculated 1.6234). The printed values are the sum of the last printed spaces, that is,
  the place of the image plane; the paraxial focus lies a few hundredths of a millimetre behind it,
  as usual for a best-focus image plane.
