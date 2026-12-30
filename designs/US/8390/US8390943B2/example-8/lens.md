# Camera lens, 7 elements, 14.46 mm, f/2.89

- lens: US8390943B2/example-8
- source: US8390943B2
- example: Example 8, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14.46
- f_number: 2.89
- half_field_deg: 42.735
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 4 aspheric surfaces. The focal length is 14.46 mm at
f/2.89, with a half field of 42.735 degrees. The table gives it focused at infinity and at one near
distance, to a magnification of -0.088.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.735 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | d11 | d13 |
|---|---|---|---|
| 1 | infinity | 1.44 | 12.76 |
| 2 | 157.16 | 4.83 | 9.37 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.562 | 0.95 | 1.53071 / 55.67 | element 1, asphere |
| 2 | 6.9 | 1.38 | air | asphere |
| 3 | 20.818 | 2.17 | 1.834 / 37.16 | element 2 |
| 4 | -20.572 | 0.67 | 1.48749 / 70.23 | element 3 |
| 5 | 96.761 | 1.82 | air |  |
| 6 | infinity | 5.19 | air | stop |
| 7 | -13.489 | 0.82 | 1.75211 / 25.05 | element 4 |
| 8 | 36.39 | 4.58 | 1.741 / 52.64 | element 5 |
| 9 | -10.497 | 0.12 | air |  |
| 10 | 25.598 | 3.82 | 1.53071 / 55.67 | element 6, asphere |
| 11 | -24.39 | d11 | air | asphere |
| 12 | -110.17 | 1 | 1.74077 / 27.79 | element 7 |
| 13 | 187.683 | d13 | air |  |
| 14 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 15 | infinity | 2.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.536 | -1.09261E-05 | -5.89657E-09 | 1.13666E-12 |
| 2 | -0.166 | -2.61853E-05 | -2.16439E-06 | -2.45117E-08 |
| 10 | -0.005 | -2.11108E-05 | 2.61003E-08 | 4.76609E-10 |
| 11 | -0.022 | 3.54665E-05 | -7.17246E-08 | 1.26379E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.46 | mm | 0.0578 | printed | lens table of Example 8 in text.md |
| image_2 | paraxial image behind the last surface | position 2 | 2.07 | mm | 0.05 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The spaces after surface 11, 13 of the patent change with the object distance. The table gives all
  printed settings.
- The patent prints the distance from the object to the image plane, 200 mm. The object distance
  from surface 1 follows from it.
