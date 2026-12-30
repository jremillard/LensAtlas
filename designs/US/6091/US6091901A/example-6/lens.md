# Zoom lens, 8 elements, 29.66 to 139.68 mm, f/4.6 to 13.15

- lens: US6091901A/example-6
- source: US6091901A
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.66 to 139.68
- f_number: 4.6 to 13.15
- half_field_deg: 30.2 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
29.66 to 139.68 mm at f/4.6 to 13.15, with a half field of 30.2 to 7.05 degrees. The table gives 2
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
| 1 | 29.66 | 4.6 | 30.2 | 1.8 | 3 | 14.47 | 5.991334 |
| 2 | 139.68 | 13.15 | 7.05 | 26.3 | 12.75 | 2 | 67.231133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -191.725 | 1.2 | 1.65594 / 32.2 | element 1 |
| 2 | 18.801 | 0.62 | air |  |
| 3 | 19.693 | 5 | 1.66504 / 56.8 | element 2 |
| 4 | -98.734 | d4 | air |  |
| 5 | -138.728 | 1 | 1.881 / 41 | element 3 |
| 6 | 28.689 | 1.82 | 1.847 / 23.8 | element 4 |
| 7 | 215.111 | 0.87 | air |  |
| 8 | 15.872 | 2.14 | 1.59713 / 38.1 | element 5 |
| 9 | 138.822 | 0.59 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -37.461 | 1 | 1.85129 / 25.2 | element 6, asphere |
| 12 | 51.051 | 2.12 | air |  |
| 13 | 47.923 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.497 | d14 | air | asphere |
| 15 | -13.076 | 1.75 | 1.68266 / 56.1 | element 8 |
| 16 | 102.808 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 12.09 | -1.3174E-04 | -2.1766E-06 | 1.0281E-07 | -3.5045E-09 |
| 14 | 0 | 6.0926E-05 | 1.7072E-07 | -2.4472E-09 | 1.7178E-10 |
| 16 | 0 | -6.647E-05 | 1.9625E-07 | -6.5471E-10 | 6.6215E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.66 | mm | 0.119 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 139.68 | mm | 0.559 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as 182.808 and taken as 102.808. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
