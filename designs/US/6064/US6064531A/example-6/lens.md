# Zoom lens, 5 elements, 29.223 to 54.89 mm, f/4.662 to 7.267

- lens: US6064531A/example-6
- source: US6064531A
- example: Example 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.223 to 54.89
- f_number: 4.662 to 7.267
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 29.223 to 54.89 mm at f/4.662 to 7.267. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 |
|---|---|---|---|---|---|---|
| 1 | 29.223 | 4.662 | not given | 2.03957 | 9.72064 | 9.072483 |
| 2 | 54.89 | 7.267 | not given | 9.72583 | 2 | 31.245951 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.4541 | 2.6 | 1.72916 / 54.68 | element 1 |
| 2 | 26.5305 | 1.6368 | 1.84666 / 23.78 | element 2 |
| 3 | 16.0072 | d3 | air |  |
| 4 | infinity | 2.0883 | air | stop |
| 5 | -6.4805 | 1.3249 | 1.58423 / 30.49 | element 3 |
| 6 | -9.2467 | 0.1 | air |  |
| 7 | 244.8718 | 3.5 | 1.52542 / 55.78 | element 4 |
| 8 | -9.0513 | d8 | air | asphere |
| 9 | -13.3998 | 1.9 | 1.52542 / 55.78 | element 5, asphere |
| 10 | 231.7527 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.7671E-04 | 1.5098E-06 | -1.7252E-08 | 5.2783E-10 |
| 9 | 0 | 1.0284E-04 | 6.463E-07 | -9.5925E-09 | 4.9389E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.223 | mm | 0.117 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.072 | mm | 0.0363 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 54.89 | mm | 0.22 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.246 | mm | 0.125 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: d3 at the second position is printed as 19.06592. With 9.72583 the printed
  focal length (54.890) and the printed back focal length fB (31.246) both follow, so this number is
  taken. It is calculated.
