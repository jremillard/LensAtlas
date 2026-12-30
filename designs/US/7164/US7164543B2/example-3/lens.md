# Zoom lens, 10 elements, 5.943 to 16.81 mm, f/2.78 to 4.97

- lens: US7164543B2/example-3
- source: US7164543B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.943 to 16.81
- f_number: 2.78 to 4.97
- half_field_deg: 33.99 to 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 10 elements and 2
aspheric surfaces. The focal length is 5.943 to 16.81 mm at f/2.78 to 4.97, with a half field of
33.99 to 12.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 5.9431 | 2.77541 | 33.99051 | 13.43483 | 1.20001 | 3.56874 | 0.621597 |
| 2 | 9.99999 | 3.6456 | 20.39463 | 6.14406 | 7.56362 | 4.49591 | 0.621537 |
| 3 | 16.81 | 4.9709 | 12.21416 | 1.19996 | 1.20001 | 15.80361 | 0.621154 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.7658 | 0.8 | 1.883 / 40.77 | element 1 |
| 2 | 5.9781 | 1.6 | air |  |
| 3 | infinity | 7.5 | 1.883 / 40.77 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -28.6229 | 0.8 | 1.883 / 40.77 | element 2 |
| 6 | 17.6839 | 1.6 | 1.79491 / 25.63 | element 3 |
| 7 | -22.1275 | d7 | air | asphere |
| 8 | infinity | 0 | air | stop |
| 9 | 6.3864 | 2 | 1.58913 / 61.24 | element 4, asphere |
| 10 | 315.2868 | 0.6 | air |  |
| 11 | 12.6168 | 1.17 | 1.84666 / 23.78 | element 5 |
| 12 | 5.7705 | 0.8 | air |  |
| 13 | 38.2216 | 1.3 | 1.6968 / 55.52 | element 6 |
| 14 | -24.8002 | d14 | air |  |
| 15 | 11.05 | 1.3 | 1.497 / 81.61 | element 7 |
| 16 | 25.1658 | 0.2 | air |  |
| 17 | 10.0164 | 2.5 | 1.84666 / 23.78 | element 8 |
| 18 | 6.9123 | d18 | air |  |
| 19 | 11.0455 | 0.8 | 1.883 / 40.77 | element 9 |
| 20 | 7.3828 | 2 | air |  |
| 21 | 16.0651 | 1.7 | 1.6968 / 55.52 | element 10 |
| 22 | -23.387 | 0.5 | air |  |
| 23 | infinity | 1.66 | 1.54437 / 70.51 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -1.8297 | -1.6461E-04 | -3.5276E-06 | 1.9733E-07 | -8.9918E-09 |
| 9 | 0.0068 | -3.5269E-04 | -3.5783E-06 | -1.6894E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9431 | mm | 0.0238 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6217 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 9.99999 | mm | 0.04 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6217 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 16.81 | mm | 0.0672 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6217 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
