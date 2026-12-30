# Zoom lens, 2 elements, 32.804 to 54.085 mm, f/6.4 to 10.6

- lens: US5835281A/table-i
- source: US5835281A
- example: Table I, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.804 to 54.085
- f_number: 6.4 to 10.6
- half_field_deg: 33.4 to 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 32.804 to 54.085 mm at f/6.4 to 10.6, with a
half field of 33.4 to 21.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 |
|---|---|---|---|---|---|
| 1 | 32.804 | 6.4 | 33.4 | 18.05 | 11.34165 |
| 2 | 42.128 | 8.3 | 27.2 | 11.75 | 25.83664 |
| 3 | 54.085 | 10.6 | 21.8 | 6.85 | 44.42404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.3662 | 3.5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -5.9102 | d2 | air | asphere |
| 3 | -18.1506 | 2.125 | 1.53522 / 40.6 | element 2 |
| 4 | -171.8729 | d4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.8614 | -3.4437E-04 | 8.0329E-10 | 1E-18 | 4.4926E-20 |
| 2 | 0.4616 | 5.0877E-05 | -2.6558E-09 | -2.2455E-15 | 6.2577E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.804 | mm | 0.131 | printed | lens table of Table I in text.md |
| f_2 | focal length | position 2 | 42.128 | mm | 0.169 | printed | lens table of Table I in text.md |
| f_3 | focal length | position 3 | 54.085 | mm | 0.216 | printed | lens table of Table I in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.324 | mm | 0.0453 | printed | lens table of Table I in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.837 | mm | 0.103 | printed | lens table of Table I in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.085 | mm | 0.176 | printed | lens table of Table I in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the aperture stop is immediately in front of the first lens. The distance is not printed. It
  does not say at what distance, so surface 1 next to it is used.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 44.424). The
  patent means something else, or the number was misread.
