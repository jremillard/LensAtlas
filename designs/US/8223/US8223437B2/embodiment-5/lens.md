# Zoom lens, 10 elements, 16.5 to 20 mm, f/4 to 4.3

- lens: US8223437B2/embodiment-5
- source: US8223437B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 20
- f_number: 4 to 4.3
- half_field_deg: 40.8 to 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Wide-angle zoom lens system". It
has 10 elements and one aspheric surface. The focal length is 16.5 to 20 mm at f/4 to 4.3, with a
half field of 40.8 to 35.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d10 | d18 |
|---|---|---|---|---|---|---|
| 1 | 16.5 | 4 | 40.8 | 14.023 | 5.616 | 37.170205 |
| 2 | 18 | 4.1 | 38.3 | 10.609 | 5.884 | 39.184839 |
| 3 | 20 | 4.3 | 35.5 | 6.809 | 6.291 | 41.899507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.402 | 1.337 | 1.7725 / 49.6 | element 1 |
| 2 | 15.482 | 5.544 | air |  |
| 3 | 29.12 | 1.407 | 1.804 / 46.6 | element 2 |
| 4 | 14.115 | 0.224 | 1.52972 / 42.7 | element 3 |
| 5 | 10.67 | 10.954 | air | asphere |
| 6 | 24.855 | 2.806 | 1.84666 / 23.8 | element 4 |
| 7 | 38.9 | d7 | air |  |
| 8 | 30.024 | 1.548 | 1.76067 / 50.4 | element 5 |
| 9 | 15.607 | 4.691 | 1.56728 / 42.7 | element 6 |
| 10 | -121.552 | d10 | air |  |
| 11 | infinity | 1.36 | air | stop |
| 12 | 29.821 | 4.497 | 1.497 / 81.6 | element 7 |
| 13 | -19.829 | 2.234 | 1.8061 / 40.9 | element 8 |
| 14 | -176.56 | 5.146 | air |  |
| 15 | 62.596 | 2.171 | 1.84666 / 23.8 | element 9 |
| 16 | 24.664 | 0.554 | air |  |
| 17 | 42.425 | 2.604 | 1.58636 / 60.9 | element 10 |
| 18 | -21.71 | d18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 3.373E-06 | -2.414E-08 | -9.047E-10 |
| 18 | 0 | 1.015E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.17 | mm | 0.149 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 39.18 | mm | 0.157 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.9 | mm | 0.168 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
