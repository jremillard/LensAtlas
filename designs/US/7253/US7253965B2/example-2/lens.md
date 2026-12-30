# Zoom lens, 18 elements, 18.5 to 195 mm, f/3.57 to 5.81

- lens: US7253965B2/example-2
- source: US7253965B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 195
- f_number: 3.57 to 5.81
- half_field_deg: 38.72 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with vibration reduction". It has
18 elements and 3 aspheric surfaces. The focal length is 18.5 to 195 mm at f/3.57 to 5.81, with a
half field of 38.72 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.57 | 38.72 | 2.07 | 29.4 | 10.1 | 38.044729 |
| 2 | 70.58 | 5.09 | 10.955 | 38 | 11 | 4.6 | 67.300536 |
| 3 | 195 | 5.81 | 4.05 | 60 | 1.8 | 3 | 79.172082 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.2298 | 2 | 1.85026 / 32.35 | element 1 |
| 2 | 64.093 | 8.8 | 1.497 / 81.61 | element 2 |
| 3 | -455.1922 | 0.1 | air |  |
| 4 | 59.0442 | 6.3 | 1.603 / 65.47 | element 3 |
| 5 | 278.8837 | d5 | air |  |
| 6 | 169.6714 | 0.15 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 116.5468 | 1.2 | 1.816 / 46.63 | element 5 |
| 8 | 14.1945 | 5.6 | air |  |
| 9 | -50.0283 | 1 | 1.816 / 46.63 | element 6 |
| 10 | 39.1951 | 0.1 | air |  |
| 11 | 27.2138 | 4.8 | 1.84666 / 23.78 | element 7 |
| 12 | -47.239 | 0.9 | air |  |
| 13 | -26.4293 | 1 | 1.788 / 47.38 | element 8 |
| 14 | -144.6464 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 40.5909 | 3 | 1.603 / 65.47 | element 9 |
| 17 | -40.5909 | 0.1 | air |  |
| 18 | 26.4211 | 3.6 | 1.497 / 81.61 | element 10 |
| 19 | -31.357 | 1 | 1.85026 / 32.35 | element 11 |
| 20 | infinity | 3 | air |  |
| 21 | -48.0486 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -50.9404 | 1 | 1.7725 / 49.61 | element 13 |
| 23 | 29.81 | 1.8 | 1.80518 / 25.43 | element 14 |
| 24 | 78.3305 | d24 | air |  |
| 25 | 80.0866 | 4.4 | 1.676974 / 54.52 | element 15, asphere |
| 26 | -32.2199 | 0.6 | air |  |
| 27 | 119.1591 | 4 | 1.48749 / 70.24 | element 16 |
| 28 | -32.095 | 1.4 | 1.834 / 37.17 | element 17 |
| 29 | 60.5341 | 1.5 | air |  |
| 30 | -119.5799 | 3.3 | 1.5168 / 64.12 | element 18 |
| 31 | -28.0454 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.0079E-05 | -4.1758E-08 | 1.3686E-10 | -2.1874E-13 |
| 21 | 0 | 9.6662E-06 | 3.2925E-09 | 0 | 0 |
| 25 | 0 | -1.9472E-05 | 2.7502E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.04456 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 70.58 | mm | 0.282 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 67.30022 | mm | 0.269 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 195 | mm | 0.78 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 79.17192 | mm | 0.317 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
