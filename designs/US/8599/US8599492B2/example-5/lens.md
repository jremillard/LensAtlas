# Zoom lens, 12 elements, 4.7 to 14.5 mm, f/3.47 to 5.82

- lens: US8599492B2/example-5
- source: US8599492B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 44.7
- f_number: 3.47 to 5.82
- half_field_deg: 40.5 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 4.7 to 44.7 mm at f/3.47 to 5.82, with a half field of 40.5
to 5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.47 | 40.5 | 0.6 | 13.29 | 2.18 | 3.1 | 1.022851 |
| 2 | 14.5 | 4.83 | 15.5 | 6.63 | 3.96 | 2.67 | 8.54 | 1.056365 |
| 3 | 44.7 | 5.82 | 5 | 15.53 | 1.09 | 12.04 | 3.24 | 1.20209 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.317 | 0.9 | 1.75211 / 25 | element 1 |
| 2 | 12.345 | 0.01 | 1.514 / 42.8 | element 2 |
| 3 | 12.345 | 3.78 | 1.495997 / 81.6 | element 3 |
| 4 | -95.512 | d4 | air | asphere |
| 5 | -80.98 | 0.7 | 1.903658 / 31.3 | element 4 |
| 6 | 5.553 | 2.59 | air |  |
| 7 | -26.327 | 0.55 | 1.487489 / 70.4 | element 5 |
| 8 | 6.442 | 0.01 | 1.514 / 42.8 | element 6 |
| 9 | 6.442 | 1.61 | 1.92286 / 20.8 | element 7 |
| 10 | 19.596 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 4.206 | 4.63 | 1.60625 / 63.7 | element 8 |
| 13 | -4.985 | 0.01 | 1.514 / 42.8 | element 9 |
| 14 | -4.985 | 0.5 | 1.903658 / 31.3 | element 10 |
| 15 | 48.607 | 0.5 | air |  |
| 16 | 6.62 | 1.02 | 1.607 / 27.6 | element 11, asphere |
| 17 | 6.369 | d17 | air | asphere |
| 18 | 17.653 | 2.22 | 1.53048 / 55.7 | element 12, asphere |
| 19 | -34.576 | d19 | air | asphere |
| 20 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 2.422E-05 | -5.047E-08 | 4.064E-10 | -5.999E-12 | 3.623E-14 |
| 16 | 0 | -7.149E-03 | -9.739E-04 | 2.329E-05 | -1E-05 | 0 |
| 17 | 0 | -3.853E-03 | -8.762E-04 | 5.384E-05 | 0 | 0 |
| 18 | 0 | -6.093E-04 | 3.127E-05 | -1.646E-06 | 0 | 0 |
| 19 | 0 | -6.924E-04 | 1.865E-05 | -8.754E-07 | -8.9E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.001 | mm | 0.028 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 14.5 | mm | 0.058 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 44.7 | mm | 0.266 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Position 3: the table gives a focal length of 44.50 mm (printed 44.67) and the image 0.2 mm behind
  the printed place. The aspheric terms do not change this; the cause is not known.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
