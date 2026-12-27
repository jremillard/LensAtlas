# Zoom lens, 11 elements, 7.5 to 66.53 mm, f/2.61 to 4.84

- lens: US7253964B2/example-3
- source: US7253964B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 7.5 to 66.53
- f_number: 2.61 to 4.84
- half_field_deg: 33.91 to 3.98
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 7.5 to 66.53 mm at f/2.61 to 4.84, with a half field of 33.91
to 3.98 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.5 | 2.61 | 33.915 | 1.7063 | 26.2279 | 6.3952 | 2.0482 | 1.631213 |
| 2 | 22.22 | 3.54 | 11.57 | 16.833 | 13.0031 | 14.5234 | 0.4746 | 1.631213 |
| 3 | 37.5 | 3.81 | 6.92 | 23.8501 | 7.869 | 16.1915 | 1.3436 | 1.631166 |
| 4 | 66.53 | 4.84 | 3.975 | 26.656 | 1.6326 | 23.6761 | 2.1096 | 1.630972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.2848 | 1 | 1.84666 | element 1 |
| 2 | 31.9444 | 6.3 | 1.497 | element 2 |
| 3 | -134.5167 | 0.1 | air |  |
| 4 | 31.8511 | 1.9 | 1.757 | element 3 |
| 5 | 43.7941 | d5 | air |  |
| 6 | -1314.022 | 1 | 1.816 | element 4 |
| 7 | 8.3694 | 3.19 | air |  |
| 8 | -20.07 | 1 | 1.755 | element 5 |
| 9 | 61.8785 | 0.15 | air |  |
| 10 | 19.536 | 2.2 | 1.84666 | element 6 |
| 11 | -102.5759 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 8.3333 | 3.2 | 1.58913 | element 7, asphere |
| 14 | -32.4601 | 0.1 | air | asphere |
| 15 | 14.7517 | 3.5 | 1.603 | element 8 |
| 16 | -12.7614 | 1.1 | 1.801 | element 9 |
| 17 | 6.0825 | 1 | air |  |
| 18 | 13.3827 | 1.8056 | 1.66672 | element 10 |
| 19 | 104.4609 | d19 | air |  |
| 20 | 83.3333 | 2.2222 | 1.72916 | element 11 |
| 21 | -35.958 | d21 | air |  |
| 22 | infinity | 2 | 1.51633 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.6964 | 3.7325E-11 | 1.1548E-06 | -4.0399E-09 | 5.51999E-18 |
| 14 | -11.8985 | 3.7325E-11 | 1.423E-06 | -2.1841E-08 | 5.1999E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.578 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 22.22 | mm | 0.0889 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.578 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 37.5 | mm | 0.15 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.578 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 66.53 | mm | 0.266 | printed | TABLE-US-00003 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.578 | mm | 0.0333 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 1.63121), `bf_2` (calculated 1.63121), `bf_3` (calculated 1.63117), `bf_4` (calculated
  1.63097). The patent means something else, or the number was misread.
