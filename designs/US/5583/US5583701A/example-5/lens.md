# Zoom lens, 16 elements, 35.8 to 67.801 mm, f/2

- lens: US5583701A/example-5
- source: US5583701A
- example: Example 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.8 to 67.801
- f_number: 2
- half_field_deg: 31.14 to 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 35.8 to 67.801 mm at f/2, with a half field of 31.14 to
17.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d23 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 35.8 | 2 | 31.14 | 0.95 | 4.133 | 10.486 | 8.08 | 0.7 | 45.069283 |
| 2 | 50.25 | 2 | 23.29 | 9.287 | 4.399 | 5.089 | 4.035 | 15.993 | 45.068974 |
| 3 | 67.801 | 2 | 17.7 | 16.954 | 3.557 | 1.05 | 1.199 | 27.591 | 45.067364 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 425.1976 | 2 | 1.80518 / 25.43 | element 1 |
| 2 | 128.8064 | 0.5 | air |  |
| 3 | 144.4125 | 6.75 | 1.497 / 81.61 | element 2 |
| 4 | -142.2381 | 0.15 | air |  |
| 5 | 48.9791 | 5.5 | 1.617 / 62.79 | element 3 |
| 6 | 131.6653 | d6 | air |  |
| 7 | 57.288 | 1.6 | 1.8061 / 33.27 | element 4 |
| 8 | 21.3406 | 4.6377 | air |  |
| 9 | -139.3862 | 1.6 | 1.66755 / 41.93 | element 5 |
| 10 | 40.7687 | 0.1 | air |  |
| 11 | 35.6379 | 4 | 1.84666 / 23.88 | element 6 |
| 12 | 683.3775 | d12 | air |  |
| 13 | -30.8798 | 1.4 | 1.617 / 62.79 | element 7 |
| 14 | 265.6447 | 0.1 | air |  |
| 15 | 126.3759 | 2.67 | 1.84666 / 23.88 | element 8 |
| 16 | 1981.0403 | d16 | air | asphere |
| 17 | infinity | 1.1777 | air | stop |
| 18 | 83.8656 | 4.2 | 1.83481 / 42.72 | element 9 |
| 19 | -105.9649 | 0.15 | air |  |
| 20 | 76.8254 | 3.85 | 1.83481 / 42.72 | element 10 |
| 21 | -209.8216 | 4.9586 | air |  |
| 22 | -40.472 | 1.5 | 1.68893 / 31.08 | element 11 |
| 23 | 425.63 | d23 | air |  |
| 24 | 372.7067 | 4.36 | 1.83481 / 42.72 | element 12, asphere |
| 25 | -47.1283 | 0.1 | air |  |
| 26 | -48.2821 | 2.67 | 1.80518 / 25.43 | element 13 |
| 27 | 107.0013 | 5.1205 | air |  |
| 28 | -244.7702 | 5.36 | 1.8044 / 39.58 | element 14 |
| 29 | -40.9956 | d29 | air |  |
| 30 | 87.2427 | 8 | 1.603 / 65.48 | element 15 |
| 31 | -51.144 | 0.4464 | air |  |
| 32 | -46.3868 | 1.75 | 1.84666 / 23.88 | element 16 |
| 33 | -88.2916 | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.8233E-06 | 3.6133E-09 | -2.6224E-11 | 5.9354E-14 |
| 24 | 0 | -2.9609E-06 | 2.7835E-09 | -9.82E-13 | 4.2203E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.8 | mm | 0.143 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 50.25 | mm | 0.201 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 67.801 | mm | 0.271 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
