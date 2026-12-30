# Zoom lens, 7 elements, 39.9 to 142.5 mm, f/5.9 to 12.01

- lens: US6339509B1/example-1
- source: US6339509B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.9 to 142.5
- f_number: 5.9 to 12.01
- half_field_deg: 27.65 to 9.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 7
elements and 4 aspheric surfaces. The focal length is 39.9 to 142.5 mm at f/5.9 to 12.01, with a
half field of 27.65 to 9.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 |
|---|---|---|---|---|---|---|
| 1 | 39.9 | 5.9 | 27.65 | 1.3 | 15.7443 | 10.258648 |
| 2 | 78.73 | 9.34 | 14.995 | 6.5074 | 6.9569 | 36.678003 |
| 3 | 142.5 | 12.01 | 9.44 | 14.8317 | 0.8 | 71.019843 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.8698 | 3.1 | 1.497 / 81.61 | element 1 |
| 2 | -40.0414 | 0.8 | 1.64769 / 33.84 | element 2 |
| 3 | -93.7341 | d3 | air |  |
| 4 | -17.0426 | 0.8 | 1.83481 / 42.72 | element 3 |
| 5 | 92.843 | 3 | 1.56732 / 42.85 | element 4 |
| 6 | -25.6159 | 5 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 38.6993 | 2.15 | 1.5145 / 63.05 | element 5, asphere |
| 9 | -18.4256 | d9 | air | asphere |
| 10 | 1263.7879 | 2.5 | 1.68893 / 31.16 | element 6, asphere |
| 11 | -38.0314 | 4 | air | asphere |
| 12 | -11.8899 | 1 | 1.8155 / 44.54 | element 7 |
| 13 | -1902.7573 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 1.5351 | 3.3673E-05 | 1.2901E-06 | -4.2454E-08 | 8.5829E-10 |
| 9 | -1.0338 | 4.9416E-05 | 1.8617E-06 | -7.7015E-08 | 1.5279E-09 |
| 10 | 10 | 1.9481E-05 | 1.1381E-06 | -2.1373E-08 | 1.0299E-10 |
| 11 | 0.1282 | -3.8424E-05 | 1.2406E-06 | -2.3479E-08 | 8.1913E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.9 | mm | 0.16 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.2586 | mm | 0.041 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 78.73 | mm | 0.315 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 36.678 | mm | 0.147 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 142.5 | mm | 0.57 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.02 | mm | 0.284 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The kappa of the patent (printed as eta in the text) is 1 + K. The table above has K.
