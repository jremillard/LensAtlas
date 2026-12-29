# Zoom lens, 7 elements, 38.9 to 164.001 mm, f/4.47 to 14.42

- lens: US6342975B1/example-4
- source: US6342975B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 164.001
- f_number: 4.47 to 14.42
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 7 elements and 7
aspheric surfaces. The focal length is 38.9 to 164.001 mm at f/4.47 to 14.42. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 38.9 | 4.471 | not given | 0.5 | 13.4465 | 7.447759 |
| 2 | 78.15 | 7.364 | not given | 6.7265 | 6.0676 | 32.796814 |
| 3 | 164.001 | 14.419 | not given | 11.0072 | 1.1694 | 86.245122 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.1708 | 2.2613 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 18.6761 | 0.8323 | air | asphere |
| 3 | 36.7081 | 2.7 | 1.497 / 81.54 | element 2, asphere |
| 4 | -27.7685 | d4 | air |  |
| 5 | -69.9363 | 0.4003 | 1.762 / 40.1 | element 3 |
| 6 | 14.6709 | 0.1 | air |  |
| 7 | 10.6462 | 3.1974 | 1.60562 / 43.7 | element 4 |
| 8 | 84.9682 | 1 | air | asphere |
| 9 | infinity | 1.9912 | air | stop |
| 10 | -91.8482 | 1.65 | 1.497 / 81.54 | element 5 |
| 11 | -12.3515 | d11 | air |  |
| 12 | -9.6745 | 5.0354 | 1.84666 / 23.78 | element 6, asphere |
| 13 | -10.2618 | 0.155 | air | asphere |
| 14 | -10.1937 | 0.8 | 1.618 / 63.33 | element 7, asphere |
| 15 | -132.9302 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.7681E-04 | -2.7538E-06 | 2.9234E-08 | -3.9489E-11 |
| 2 | 0 | -2.7775E-04 | -4.5147E-06 | 4.2166E-08 | 2.9487E-10 |
| 3 | 0 | 9.1316E-05 | -2.2087E-06 | -3.4187E-08 | 1.019E-09 |
| 8 | 0 | 2.0947E-04 | 2.1957E-06 | -5.7366E-08 | 1.3931E-09 |
| 12 | 0 | 1.1958E-04 | 6.9693E-07 | 1.091E-08 | -4.4922E-11 |
| 13 | 0 | 3.6135E-05 | 3.121E-06 | -3.9286E-08 | 3.0345E-10 |
| 14 | 0 | 1.731E-05 | 3.9862E-06 | -5.4764E-08 | 4.0362E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.448 | mm | 0.0298 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 78.15 | mm | 0.313 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 32.797 | mm | 0.131 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 164.001 | mm | 0.656 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.241 | mm | 0.345 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
