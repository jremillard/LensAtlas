# Zoom lens, 8 elements, 1 to 3 mm, f/2.83 to 4.8

- lens: US6903878B2/example-4
- source: US6903878B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3
- f_number: 2.83 to 4.8
- half_field_deg: 35 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
8 elements and 3 aspheric surfaces. The focal length is 1 to 3 mm at f/2.83 to 4.8, with a half
field of 35 to 13.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.83 | 35 | 2.63 | 0.96 | 0.81 | 0.54 | 0.168677 |
| 2 | 1.89 | not given | not given | 0.68 | 0.64 | 2.08 | 0.31 | 0.175922 |
| 3 | 3 | 4.8 | 13.15 | 0.25 | 0.13 | 3.45 | 0.06 | 0.183435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.529 | 0.22 | 1.6747 / 54.9 | element 1 |
| 2 | 1.471 | 0.27 | air | asphere |
| 3 | 3.362 | 0.13 | 1.743997 / 44.8 | element 2 |
| 4 | 1.78 | 0.23 | air |  |
| 5 | 1.981 | 0.3 | 1.84666 / 23.8 | element 3 |
| 6 | 3.928 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 1.31 | 0.5 | 1.6935 / 53.2 | element 4, asphere |
| 9 | -3.193 | 0.05 | air |  |
| 10 | -2.314 | 0.17 | 1.567322 / 42.8 | element 5 |
| 11 | 1.231 | 0.19 | air |  |
| 12 | 5.688 | 0.12 | 1.84666 / 23.8 | element 6 |
| 13 | 1.62 | 0.5 | 1.772499 / 49.6 | element 7 |
| 14 | -2.796 | d14 | air |  |
| 15 | 3.786 | 0.33 | 1.58313 / 59.5 | element 8, asphere |
| 16 | -23.999 | d16 | air |  |
| 17 | infinity | 0.72 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.7499E-02 | -1.95531E-02 | -9.69365E-03 | -6.49331E-03 |
| 8 | 0 | -3.32754E-02 | 8.56558E-03 | 0 | 0 |
| 15 | 0 | -3.96875E-02 | 2.56906E-02 | -7.01192E-02 | 5.6628E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.89 | mm | 0.00756 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 3 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 1.89984). The
  patent means something else, or the number was misread.
