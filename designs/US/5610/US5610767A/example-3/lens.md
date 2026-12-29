# Zoom lens, 6 elements, 29 to 48.5 mm, f/4.7 to 8.5

- lens: US5610767A/example-3
- source: US5610767A
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 48.5
- f_number: 4.7 to 8.5
- half_field_deg: 35.9 to 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system with small
numbers of lenses and wide viewing angle". It has 6 elements and 2 aspheric surfaces. The focal
length is 29 to 48.5 mm at f/4.7 to 8.5, with a half field of 35.9 to 21.8 degrees. The table gives
3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 29 | 4.7 | 35.9 | 6.75 | 11.46487 |
| 2 | 35 | 5.6 | 31.3 | 5.3 | 16.87866 |
| 3 | 48.5 | 8.5 | 21.8 | 2.79 | 34.30176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.241 | 1.5 | 1.8061 / 40.9 | element 1 |
| 2 | -50.671 | 1 | air |  |
| 3 | -143.2 | 2.5 | 1.58547 / 29.9 | element 2, asphere |
| 4 | -29.868 | 0.3 | air |  |
| 5 | 30.164 | 3.51 | 1.54072 / 47.2 | element 3 |
| 6 | -5.164 | 2.9 | 1.84666 / 23.8 | element 4 |
| 7 | -8.648 | d7 | air |  |
| 8 | -104.763 | 2.41 | 1.58547 / 29.9 | element 5, asphere |
| 9 | -23.773 | 3.69 | air |  |
| 10 | -7.415 | 1.4 | 1.8061 / 40.9 | element 6 |
| 11 | -49.211 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -1.7152389E-04 | 1.9870075E-06 | 1.6706777E-08 |
| 8 | 0 | 1.5068294E-04 | 1.0020136E-06 | 2.1509303E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.48 | mm | 0.0459 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 16.92 | mm | 0.0677 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 34.31 | mm | 0.137 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 53.9768). The
  half field of 21.8 degrees belongs to about 54 mm, so the printed 48.5 mm is a misprint, probably
  copied from the example before.
