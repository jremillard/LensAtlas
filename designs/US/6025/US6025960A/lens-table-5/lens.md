# Zoom lens, 8 elements, 28 to 96.9 mm, f/4.7 to 10.2

- lens: US6025960A/lens-table-5
- source: US6025960A
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28 to 96.9
- f_number: 4.7 to 10.2
- half_field_deg: 31 to 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 8 elements
and 2 aspheric surfaces. The focal length is 28 to 96.9 mm at f/4.7 to 10.2, with a half field of 31
to 9.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 28 | 4.7 | 31 | 2.5 | 10.6438 | 5.848163 |
| 2 | 51.9 | 6.9 | 17.8 | 8.7997 | 5.0388 | 23.484018 |
| 3 | 96.9 | 10.2 | 9.9 | 12.9234 | 1.5 | 55.874004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -105.9614 | 1.5 | 1.834 / 37.16 | element 1 |
| 2 | 105.9614 | 0.2 | air |  |
| 3 | 18.3149 | 3.0096 | 1.48749 / 70.23 | element 2 |
| 4 | -110.8653 | d4 | air |  |
| 5 | -13.8794 | 1.2 | 1.65844 / 50.88 | element 3 |
| 6 | 42.4731 | 0.3 | air |  |
| 7 | 17.9366 | 2.495 | 1.69895 / 30.13 | element 4 |
| 8 | infinity | 0.8 | air |  |
| 9 | infinity | 1.8 | air | stop |
| 10 | 17.4325 | 1.2 | 1.78472 / 25.68 | element 5 |
| 11 | 9.8817 | 3.6732 | 1.58913 / 61.14 | element 6 |
| 12 | -17.3047 | d12 | air | asphere |
| 13 | -14.0821 | 3.1454 | 1.69895 / 30.13 | element 7, asphere |
| 14 | -11.6355 | 1.682 | air |  |
| 15 | -10.3579 | 1.4 | 1.64 / 60.07 | element 8 |
| 16 | 96.5907 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0.2069 | 1.5292E-04 | 7.0801E-07 | 1.7439E-09 |
| 13 | -0.9265 | 2.7087E-05 | 3.0339E-07 | -1.842E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28 | mm | 0.112 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 51.9 | mm | 0.208 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 96.9 | mm | 0.388 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
