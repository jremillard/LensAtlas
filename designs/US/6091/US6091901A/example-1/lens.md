# Zoom lens, 8 elements, 23.07 to 108.65 mm, f/4.6 to 13.15

- lens: US6091901A/example-1
- source: US6091901A
- example: Example 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 23.07 to 108.65
- f_number: 4.6 to 13.15
- half_field_deg: 36.8 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
23.07 to 108.65 mm at f/4.6 to 13.15, with a half field of 36.8 to 9 degrees. The table gives 2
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
| 1 | 23.07 | 4.6 | 36.8 | 1.75 | 3 | 10.45 | 6.008096 |
| 2 | 108.65 | 13.15 | 9 | 18.15 | 13.31 | 2 | 47.916025 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 395.08 | 1.2 | 1.78178 / 25.7 | element 1 |
| 2 | 16.176 | 0.65 | air |  |
| 3 | 17.088 | 3.45 | 1.70385 / 54.6 | element 2 |
| 4 | -67.697 | d4 | air |  |
| 5 | -31.42 | 1 | 1.87551 / 41.3 | element 3 |
| 6 | 17.757 | 1.88 | 1.847 / 23.8 | element 4 |
| 7 | -179.302 | 1.83 | air |  |
| 8 | 15.81 | 1.98 | 1.61192 / 38.1 | element 5 |
| 9 | -88.737 | 0.2 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -14.921 | 1 | 1.847 / 23.8 | element 6, asphere |
| 12 | -130.115 | 0.64 | air |  |
| 13 | 64.398 | 5 | 1.58551 / 61.2 | element 7 |
| 14 | -7.781 | d14 | air | asphere |
| 15 | -10.657 | 1.75 | 1.881 / 41 | element 8 |
| 16 | -10345.97 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 6.0689 | -7.823E-05 | -2.9198E-06 | 2.4093E-07 | -2.0559E-09 |
| 14 | 0 | 1.3212E-04 | 1.1836E-06 | -1.955E-08 | 1.1472E-09 |
| 16 | 0 | -1.2768E-04 | 5.9753E-07 | -2.6892E-09 | 4.5436E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.07 | mm | 0.0923 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 108.65 | mm | 0.435 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
