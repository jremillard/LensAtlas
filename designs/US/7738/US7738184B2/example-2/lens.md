# Zoom lens, 13 elements, 9.151 to 17.662 mm, f/4.08 to 5.72

- lens: US7738184B2/example-2
- source: US7738184B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.151 to 17.662
- f_number: 4.08 to 5.72
- half_field_deg: 51.4 to 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 13 elements and 6 aspheric surfaces. The focal length is 9.151 to 17.662 mm at
f/4.08 to 5.72, with a half field of 51.4 to 32.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d23 |
|---|---|---|---|---|---|---|
| 1 | 9.151 | 4.08 | 51.4 | 5.05 | 21.44 | 33.392403 |
| 2 | 12.712 | 4.82 | 41.5 | 5.05 | 10.6 | 40.95968 |
| 3 | 17.662 | 5.72 | 32.3 | 5.05 | 2.8 | 51.443933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 254.51 | 3.2 | 1.5831 / 59.4 | element 1, asphere |
| 2 | 11.31 | 11 | air | asphere |
| 3 | 102.36 | 3 | 1.5254 / 55.8 | element 2, asphere |
| 4 | 137.21 | d4 | air | asphere |
| 5 | infinity | 1.3 | 1.6031 / 60.6 | element 3 |
| 6 | 19.94 | 3.3 | air |  |
| 7 | -67.95 | 1.2 | 1.6031 / 60.6 | element 4 |
| 8 | 51.37 | 0.1 | air |  |
| 9 | 23.52 | 3.5 | 1.6889 / 31.1 | element 5 |
| 10 | -318.08 | d10 | air |  |
| 11 | infinity | 0.7 | air | stop |
| 12 | 16.25 | 3.3 | 1.6034 / 38 | element 6 |
| 13 | -20.74 | 1 | 1.4875 / 70.2 | element 7 |
| 14 | 235.14 | 0.4 | air |  |
| 15 | 26.13 | 2.8 | 1.4875 / 70.2 | element 8 |
| 16 | -20.5 | 1.2 | 1.883 / 40.8 | element 9 |
| 17 | 12.41 | 3.5 | 1.4875 / 70.2 | element 10 |
| 18 | -33.25 | 0.2 | air |  |
| 19 | 56.07 | 4.3 | 1.4875 / 70.2 | element 11 |
| 20 | -10.22 | 1.2 | 1.7859 / 44.2 | element 12 |
| 21 | 66.6 | 0.3 | air |  |
| 22 | 51.13 | 7.3 | 1.497 / 81.5 | element 13, asphere |
| 23 | -12.25 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.365E-05 | -1.136E-08 | 3.949E-12 | 1.589E-14 | -1.508E-17 |
| 2 | -1.32 | 9.964E-06 | 5.843E-08 | -7.707E-12 | -1.816E-12 | 0 |
| 3 | 0 | -5.678E-05 | 1.656E-07 | 7.063E-10 | -3.993E-12 | 0 |
| 4 | 0 | 1.859E-05 | 2.852E-07 | 6.979E-10 | 6.88E-12 | 0 |
| 22 | -5.09 | -2.372E-05 | 1.382E-07 | 1.285E-09 | -8.015E-12 | 0 |
| 23 | -0.45 | 1.176E-06 | 7.896E-10 | -9.559E-10 | 9.801E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.151 | mm | 0.0366 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.53 | mm | 0.134 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 12.712 | mm | 0.0508 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.14 | mm | 0.165 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.662 | mm | 0.0706 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.72 | mm | 0.207 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 33.3924),
  `bf_2` (calculated 40.9597), `f_3` (calculated 17.5874), `bf_3` (calculated 51.4439). The sum of
  the printed spaces is also 0.13 mm longer than the printed total length, so one number of the
  table is probably misprinted; which one was not found.
- The program had taken the spaces for an object at 250 mm. They are now those for an object at
  infinity.
