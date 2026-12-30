# Zoom lens, 8 elements, 28.02 to 131.94 mm, f/4.6 to 13.15

- lens: US6091901A/example-4
- source: US6091901A
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.02 to 131.94
- f_number: 4.6 to 13.15
- half_field_deg: 31.65 to 7.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
28.02 to 131.94 mm at f/4.6 to 13.15, with a half field of 31.65 to 7.45 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 28.02 | 4.6 | 31.65 | 1.75 | 3 | 13.39 | 5.9958 |
| 2 | 131.94 | 13.15 | 7.45 | 24.64 | 12.14 | 2 | 66.796592 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -94.083 | 1.2 | 1.64873 / 32.8 | element 1 |
| 2 | 18.077 | 0.62 | air |  |
| 3 | 19.019 | 4.68 | 1.65266 / 57.4 | element 2 |
| 4 | -66.921 | d4 | air |  |
| 5 | -113.809 | 1 | 1.881 / 41 | element 3 |
| 6 | 28.739 | 1.82 | 1.847 | element 4 |
| 7 | 278.504 | 0.8 | air |  |
| 8 | 15.358 | 2.14 | 1.59856 / 37.9 | element 5 |
| 9 | 148.984 | 0.58 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -34.46 | 1 | 1.8498 / 24.7 | element 6, asphere |
| 12 | 57.762 | 1.93 | air |  |
| 13 | 49.572 | 5 | 1.48762 / 70.3 | element 7 |
| 14 | -9.012 | d14 | air | asphere |
| 15 | -12.763 | 1.75 | 1.697 / 55.5 | element 8 |
| 16 | 89.781 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 14.396 | -1.4263E-04 | -1.878E-06 | 6.5434E-08 | -2.4923E-09 |
| 14 | 0 | 7.4931E-05 | 4.422E-07 | -8.3272E-09 | 3.0566E-10 |
| 16 | 0 | -7.5242E-05 | 2.4318E-07 | -7.364E-10 | 7.0852E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.02 | mm | 0.112 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 131.94 | mm | 0.528 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
