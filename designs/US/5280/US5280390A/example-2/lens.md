# Zoom lens, 9 elements, 25.86 to 48.5 mm, f/3.9 to 7.4

- lens: US5280390A/example-2
- source: US5280390A
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.86 to 48.5
- f_number: 3.9 to 7.4
- half_field_deg: 39.3 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 25.86 to 48.5 mm at f/3.9 to 7.4, with a half field of 39.3
to 24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.097 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.86 | 3.9 | 39.3 | 7.556 | 9.474517 |
| 2 | 48.5 | 7.4 | 24.3 | 1.49 | 37.255886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.507 | 1.4 | 1.835 / 43.8 | element 1 |
| 2 | 10.924 | 4.404 | air |  |
| 3 | -29.75 | 1.5 | 1.73077 / 40.5 | element 2, asphere |
| 4 | -28.694 | 0.15 | air |  |
| 5 | 13.623 | 3.712 | 1.66047 / 38.4 | element 3 |
| 6 | -310.028 | 4.545 | air |  |
| 7 | 24.058 | 3.693 | 1.48749 / 70.2 | element 4 |
| 8 | -9.206 | 1.4 | 1.84666 / 23.8 | element 5 |
| 9 | -15.887 | 2.194 | air |  |
| 10 | -19.365 | 1.4 | 1.49176 / 57.4 | element 6 |
| 11 | -14.762 | d11 | air | asphere |
| 12 | -22.566 | 2.699 | 1.80518 / 25.4 | element 7 |
| 13 | -12.537 | 2.046 | air |  |
| 14 | -10.937 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -26.229 | 2.1 | air |  |
| 16 | -13.217 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -33.075 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.4093905E-05 | 7.8354397E-08 | -1.1477075E-09 |
| 11 | 0 | 7.9716066E-05 | 2.3533852E-06 | -1.5660346E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.86 | mm | 0.103 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.37 | mm | 0.0375 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.25 | mm | 0.149 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- With 7.600 instead of 7.556 behind surface 11 the focal length and the back focus of position 1
  would both be as printed.
- Stop: the text says that it is between the cemented lens and the positive lens of the second half
  of the first group.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.47452). The
  patent means something else, or the number was misread.
