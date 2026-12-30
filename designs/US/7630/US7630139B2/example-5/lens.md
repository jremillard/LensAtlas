# Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.5

- lens: US7630139B2/example-5
- source: US7630139B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.743 to 32.255
- f_number: 3.5 to 5.5
- half_field_deg: 38.63 to 6.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens, image pickup apparatus and
digital equipment". It has 13 elements and 3 aspheric surfaces. The focal length is 4.743 to 32.255
mm at f/3.5 to 5.5, with a half field of 38.63 to 6.38 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.743 | 3.5 | 38.635 | 13.5791 | 0.5649 | 8.9628 | 0.7341 | 10.6326 | 0.496952 |
| 2 | 13.414 | 3.801 | 14.541 | 4.5571 | 12.7541 | 5.7956 | 2.6617 | 8.7051 | 0.495675 |
| 3 | 32.255 | 5.5 | 6.379 | 1.33 | 20.7767 | 1 | 8.8286 | 2.5382 | 0.489131 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7449.149 | 0.7 | 1.81474 / 37 | element 1 |
| 2 | 11.474 | 2.89 | air | asphere |
| 3 | infinity | 13.95 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 20.568 | 1.23 | 1.92286 / 20.9 | element 2 |
| 6 | 44.48 | 0.6 | 1.697 / 48.5 | element 3 |
| 7 | 15.893 | d7 | air |  |
| 8 | 64.918 | 0.6 | 1.84666 / 23.8 | element 4 |
| 9 | 14.063 | 2.52 | 1.72916 / 54.7 | element 5 |
| 10 | -47.981 | 0.1 | air |  |
| 11 | 16.575 | 2.09 | 1.72916 / 54.7 | element 6 |
| 12 | -122.416 | d12 | air |  |
| 13 | -17.657 | 0.6 | 1.83481 / 42.7 | element 7 |
| 14 | 5.449 | 1 | 1.92286 / 20.9 | element 8 |
| 15 | 11.512 | d15 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 6.85 | 1.9 | 1.65844 / 50.8 | element 9 |
| 18 | 166.553 | 2.6 | air |  |
| 19 | 17.304 | 2.15 | 1.497 / 81.6 | element 10 |
| 20 | -6.595 | 0.6 | 1.80486 / 24.7 | element 11 |
| 21 | -16.486 | 1.05 | air | asphere |
| 22 | -10.589 | 0.7 | 1.90366 / 31.3 | element 12 |
| 23 | 45.686 | d23 | air |  |
| 24 | 55.258 | 2.14 | 1.53048 / 55.7 | element 13, asphere |
| 25 | -9.812 | d25 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.0539E-04 | -8.5696E-07 | 6.5791E-09 | -6.0994E-11 |
| 21 | 0 | 9.7219E-04 | 1.612E-05 | 4.4945E-07 | 6.315E-08 |
| 24 | 0 | 1.3588E-04 | -1.1496E-05 | 5.2546E-07 | -1.1494E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.743 | mm | 0.019 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.414 | mm | 0.0537 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 32.255 | mm | 0.129 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
