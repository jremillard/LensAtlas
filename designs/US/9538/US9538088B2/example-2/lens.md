# Zoom lens, 16 elements, 16.48 to 77.6 mm, f/3.6 to 4.63

- lens: US9538088B2/example-2
- source: US9538088B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.48 to 77.6
- f_number: 3.6 to 4.63
- half_field_deg: 40.75 to 10.37
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 6 aspheric surfaces. The focal length is 16.48 to 77.6 mm at f/3.6 to 4.63, with a half
field of 40.75 to 10.37 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.6 | 40.75 | 0.8 | 12.291 | 4.659 | 4.879 | 4.942 | 14.319 |
| 2 | 46.73 | 4.4 | 16.9 | 18.588 | 3.816 | 1.233 | 3.081 | 6.74 | 36.946 |
| 3 | 77.6 | 4.63 | 10.37 | 31.094 | 1.5 | 0.8 | 2.4 | 7.421 | 46.074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.265 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 47.862 | 4.9 | 1.497 / 81.61 | element 2 |
| 3 | 265.054 | 0.1 | air |  |
| 4 | 44.7 | 4.54 | 1.48749 / 70.44 | element 3 |
| 5 | 195.729 | d5 | air |  |
| 6 | 106.23 | 1.4 | 1.88202 / 37.22 | element 4, asphere |
| 7 | 11.948 | 5.45 | air | asphere |
| 8 | -29.099 | 0.8 | 1.59349 / 67 | element 5 |
| 9 | 16.079 | 3.37 | 1.84666 / 23.78 | element 6 |
| 10 | -86.499 | 1.59 | air |  |
| 11 | -16.604 | 0.85 | 1.91082 / 35.25 | element 7 |
| 12 | -25.767 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 28.394 | 2.18 | 1.83441 / 37.29 | element 8, asphere |
| 15 | 206.156 | 0.25 | air |  |
| 16 | 25.044 | 4.87 | 1.497 / 81.61 | element 9 |
| 17 | -14.559 | 0.8 | 1.91082 / 35.25 | element 10 |
| 18 | -172.078 | d18 | air |  |
| 19 | 42.645 | 3.32 | 1.8061 / 40.73 | element 11, asphere |
| 20 | -23.173 | 0.25 | air | asphere |
| 21 | -750 | 0.85 | 1.91082 / 35.25 | element 12 |
| 22 | 13.694 | 4.4 | 1.48749 / 70.44 | element 13 |
| 23 | -35.63 | 1 | air |  |
| 24 | 27.571 | 2.02 | 1.59349 / 67 | element 14 |
| 25 | 135.889 | d25 | air |  |
| 26 | -788.952 | 1 | 1.59201 / 67.02 | element 15 |
| 27 | 15.161 | d27 | air | asphere |
| 28 | 30.313 | 2.49 | 1.56732 / 42.84 | element 16 |
| 29 | 100 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.2782E-05 | 8.3224E-09 | -4.5531E-10 | 1.7153E-12 |
| 7 | 0 | 6.0932E-06 | 1.578E-07 | -1.5242E-10 | 0 |
| 14 | 0 | -6.2287E-07 | 1.0187E-08 | 1.181E-11 | 4.7617E-13 |
| 19 | 0 | -4.9922E-05 | -4.6357E-08 | 3.0773E-10 | 4.1301E-12 |
| 20 | 0 | -2.3256E-06 | -1.4588E-07 | 8.7115E-10 | 0 |
| 27 | 0 | -1.4279E-05 | -2.2288E-07 | 5.955E-10 | -1.1196E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 46.73 | mm | 0.187 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 77.6 | mm | 0.31 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
