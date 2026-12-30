# Zoom lens, 3 elements, 36.1 to 58.5 mm, f/5.8 to 9.31

- lens: US6011648A/table-6
- source: US6011648A
- example: Table 6, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.1 to 58.5
- f_number: 5.8 to 9.31
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Optical system having an optical element made of
resin". It has 3 elements and one aspheric surface. The focal length is 36.1 to 58.5 mm at f/5.8 to
9.31. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 |
|---|---|---|---|---|---|
| 1 | 36.1 | 5.8 | not given | 6.492 | 13.476919 |
| 2 | 46 | 6.99 | not given | 3.965 | 25.618211 |
| 3 | 58.5 | 9.31 | not given | 2 | 40.936452 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.073 | 7.116 | 1.493 / 58.34 | element 1, asphere |
| 2 | -8.067 | 1 | air |  |
| 3 | infinity | d3 | air | stop |
| 4 | -17.119 | 5 | 1.62017 / 24.01 | element 2 |
| 5 | -20.145 | 3.4 | air |  |
| 6 | -6.688 | 3.349 | 1.67339 / 29.25 | element 3 |
| 7 | -12.853 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.1911E-04 | 7.2617E-06 | -1.1519E-06 | 2.3222E-08 | -2.0128E-09 | 1.7255E-10 | 6.0774E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.1 | mm | 0.144 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 46 | mm | 0.184 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 58.5 | mm | 0.234 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
