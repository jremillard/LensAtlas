# Zoom lens, 6 elements, 39.6 to 110.6 mm, f/3.9 to 11.8

- lens: US6404562B1/example-8
- source: US6404562B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.6 to 110.6
- f_number: 3.9 to 11.8
- half_field_deg: 28 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 6 elements and 5 aspheric
surfaces. The focal length is 39.6 to 110.6 mm at f/3.9 to 11.8, with a half field of 28 to 11
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.8 behind surface 8, as printed in the patent.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 39.6 | 3.9 | 28 | 16.53 | 8.432617 |
| 2 | 66.3 | not given | not given | 8.54 | 33.746909 |
| 3 | 110.6 | 11.8 | 11 | 3.8 | 75.709448 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.54814 / 45.8 | element 1 |
| 2 | -90 | 1.2 | air |  |
| 3 | -29.398 | 1.8 | 1.583 / 30 | element 2, asphere |
| 4 | 510.396 | 4.3 | air | asphere |
| 5 | 58.16 | 2.4 | 1.525 / 56 | element 3, asphere |
| 6 | -56.226 | 0.5 | air |  |
| 7 | -311.813 | 4.5 | 1.48749 / 70.2 | element 4 |
| 8 | -16.559 | d8 | air |  |
| 9 | -84.055 | 2.2 | 1.525 / 56 | element 5, asphere |
| 10 | -85.521 | 6.3 | air | asphere |
| 11 | -10.986 | 1.5 | 1.6968 / 55.5 | element 6 |
| 12 | -27.116 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 9.0599 | -1.6122E-04 | 3.1527E-06 | -1.4541E-08 | 8.6405E-11 |
| 4 | -19730 | -1.6689E-04 | 2.684E-06 | -1.3752E-09 | -7.4763E-11 |
| 5 | -40.104 | -2.5746E-05 | -9.6321E-08 | 7.5206E-09 | -7.64E-11 |
| 9 | 70.703 | 1.3157E-04 | 5.099E-07 | 3.6091E-09 | 3.2895E-11 |
| 10 | -16.244 | 2.9156E-05 | 9.5216E-07 | -8.1202E-09 | 1.176E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.6 | mm | 0.158 | printed | lens table of Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.44 | mm | 0.0338 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 66.3 | mm | 0.265 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 110.6 | mm | 0.442 | printed | lens table of Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.68 | mm | 0.303 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
