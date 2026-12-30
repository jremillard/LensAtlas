# Zoom lens, 10 elements, 5.07 to 17.43 mm, f/3.57 to 5.09

- lens: US8373774B2/example-2
- source: US8373774B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 17.43
- f_number: 3.57 to 5.09
- half_field_deg: 39.1 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having optical path
reflecting zoom lens". It has 10 elements and 7 aspheric surfaces. The focal length is 5.07 to 17.43
mm at f/3.57 to 5.09, with a half field of 39.1 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.57 | 39.1 | 0.5 | 6.93 | 7.68 | 3 | 4.47 |
| 2 | 9.37 | 4.37 | 20.9 | 4.47 | 2.96 | 5.39 | 5.51 | 4.25 |
| 3 | 17.43 | 5.09 | 11.6 | 6.59 | 0.84 | 1.16 | 10.48 | 3.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 494.305 | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 11.811 | 2.81 | air | asphere |
| 3 | infinity | 9 | 1.834 / 37.16 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 9.368 | 2.55 | 1.713 / 53.87 | element 2, asphere |
| 6 | -40.214 | d6 | air | asphere |
| 7 | -22.842 | 0.7 | 1.883 / 40.76 | element 3 |
| 8 | 14.261 | 1.15 | air |  |
| 9 | -13.699 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 20.441 | 1.8 | 1.92286 / 20.88 | element 5 |
| 11 | -20.24 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.979 | 1.95 | 1.61772 / 49.81 | element 6, asphere |
| 14 | -66.841 | 0.2 | air | asphere |
| 15 | 15.96 | 2.43 | 1.497 / 81.54 | element 7 |
| 16 | -18.074 | 0.1 | air |  |
| 17 | 10.141 | 1.73 | 1.48749 / 70.23 | element 8 |
| 18 | 60.508 | 0.8 | 1.92286 / 20.88 | element 9 |
| 19 | 4.794 | d19 | air |  |
| 20 | 20.078 | 2 | 1.497 / 81.54 | element 10, asphere |
| 21 | -32.393 | d21 | air | asphere |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -2.7364E-04 | 1.4504E-06 | -1.8043E-08 | 1.0118E-11 |
| 5 | 0 | -1.661E-04 | -2.1998E-06 | 3.7691E-08 | 8.0754E-10 |
| 6 | 0 | 9.0942E-05 | -2.7554E-06 | 8.6822E-08 | 2.9636E-10 |
| 13 | 0 | 1.4635E-04 | 1.324E-06 | 1.8472E-06 | -1.6558E-08 |
| 14 | 0 | 7.3575E-04 | 4.9561E-06 | 2.2287E-06 | 0 |
| 20 | 0 | -1.1206E-03 | 0 | 0 | 0 |
| 21 | 0 | -1.1206E-03 | 1.9313E-06 | 1.1559E-06 | -2.5715E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.37 | mm | 0.0375 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.43 | mm | 0.0697 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
