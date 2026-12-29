# Zoom lens, 2 elements, 31.999 to 53.998 mm, f/6.4 to 10.8

- lens: US5835281A/table-iii
- source: US5835281A
- example: Table III, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.999 to 53.998
- f_number: 6.4 to 10.8
- half_field_deg: 34.05 to 21.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Simplified zoom lens". It has 2
elements and 2 aspheric surfaces. The focal length is 31.999 to 53.998 mm at f/6.4 to 10.8, with a
half field of 34.05 to 21.85 degrees. The table gives 3 positions.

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
| 1 | 31.999 | 6.4 | 34.05 | 19.211 | 9.892907 |
| 2 | 42.434 | 8.5 | 27 | 11.75 | 26.39276 |
| 3 | 53.998 | 10.8 | 21.85 | 6.85 | 44.67898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.986 | 5 | 1.49023 / 57.6 | element 1, asphere |
| 2 | -7.0713 | d2 | air | asphere |
| 3 | -19.051 | 2.125 | 1.53522 / 40.6 | element 2 |
| 4 | -216.2229 | d4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 5.9701 | -3.3939E-04 | 2.6398E-05 | -1.162E-05 | 7.9416E-07 |
| 2 | 0.6652 | 1.7389E-04 | 1.4162E-06 | -2.2455E-15 | 1.2614E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.999 | mm | 0.128 | printed | lens table of Table III in text.md |
| f_2 | focal length | position 2 | 42.434 | mm | 0.17 | printed | lens table of Table III in text.md |
| f_3 | focal length | position 3 | 53.998 | mm | 0.216 | printed | lens table of Table III in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.898 | mm | 0.0396 | printed | lens table of Table III in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.393 | mm | 0.106 | printed | lens table of Table III in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.679 | mm | 0.179 | printed | lens table of Table III in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the aperture stop is immediately in front of the first lens. The distance is not printed. It
  does not say at what distance, so surface 1 next to it is used.
