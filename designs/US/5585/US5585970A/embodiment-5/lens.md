# Zoom lens, 12 elements, 24.696 to 101.855 mm, f/3.67 to 5.99

- lens: US5585970A/embodiment-5
- source: US5585970A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.696 to 101.855
- f_number: 3.67 to 5.99
- half_field_deg: 42.65 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with high zoom ratio". It has 12
elements and 2 aspheric surfaces. The focal length is 24.696 to 101.855 mm at f/3.67 to 5.99, with a
half field of 42.65 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 24.6964 | 3.67 | 42.65 | 52.2024 | 1 | 14.9309 | 38.08912 |
| 2 | 48.9891 | not given | not given | 16.9518 | 5.1699 | 7.5126 | 56.58425 |
| 3 | 101.8551 | 5.99 | 11.9 | 1 | 9.0763 | 1 | 97.55738 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1605.42 | 2 | 1.835 / 42.97 | element 1, asphere |
| 2 | 32.9109 | 6.7004 | air |  |
| 3 | 143.971 | 2 | 1.48749 / 70.45 | element 2 |
| 4 | 29.5201 | 5.9264 | 1.84666 / 23.83 | element 3 |
| 5 | 53.8745 | d5 | air |  |
| 6 | 45.1454 | 1.1 | 1.84666 / 23.83 | element 4 |
| 7 | 25.5773 | 4.5801 | 1.48749 / 70.45 | element 5 |
| 8 | -123.6291 | 0.1 | air |  |
| 9 | 30.0545 | 3.7065 | 1.5168 / 64.2 | element 6 |
| 10 | 328.0298 | 0.1 | air |  |
| 11 | 34.6513 | 2.9698 | 1.58313 / 59.44 | element 7 |
| 12 | 120.4928 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | -334.0987 | 2.9046 | 1.8061 / 33.27 | element 8 |
| 15 | -28.2351 | 1 | 1.5168 / 64.2 | element 9 |
| 16 | 43.1811 | 1.6191 | air |  |
| 17 | -54.692 | 1.1 | 1.81584 / 46.54 | element 10 |
| 18 | 136.8433 | d18 | air |  |
| 19 | 96.9585 | 1.2 | 1.84666 / 23.83 | element 11, asphere |
| 20 | 45.1047 | 5.3598 | 1.48749 / 70.45 | element 12 |
| 21 | -39.2857 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.175E-06 | -6.822E-10 | -2.754E-13 | 4.061E-16 |
| 19 | 0 | -1.234E-05 | -2.421E-08 | 6.472E-11 | -3.629E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.6964 | mm | 0.0988 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 48.9891 | mm | 0.196 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.8551 | mm | 0.407 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.0891 | mm | 0.152 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.5842 | mm | 0.226 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 97.5573 | mm | 0.39 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 19, A10. The table gives -3.629E-12, and this file uses -3.629E-13
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 5 times smaller, and over the field about 16 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: with C10 of surface 19 ten times smaller (-3.629E-13) the spots of positions 2 and 3 are
  ten to seventy times smaller, so the printed exponent is probably a misprint. It is left as
  printed.
