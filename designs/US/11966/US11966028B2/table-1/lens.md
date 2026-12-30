# Miniature camera lens, 5 elements, 3.73 mm, f/2.45

- lens: US11966028B2/table-1
- source: US11966028B2
- example: Table 1, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.73
- f_number: 2.45
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by JIANGXI LIANYI OPTICS CO., LTD from the patent "Optical lens, camera
module and front camera". It has 5 elements and 10 aspheric surfaces. The focal length is 3.73 mm at
f/2.45, with a half field of 41.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 1.610065 | 0.86016 | 1.54 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 8.377256 | 0.030181 | air | 2 in the patent, asphere |
| 4 | 10.27445 | 0.216748 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 3.926787 | 0.256596 | air | 4 in the patent, asphere |
| 6 | 3.699464 | 0.317756 | 1.64 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 4.177242 | 0.380121 | air | 6 in the patent, asphere |
| 8 | -7.83723 | 0.752174 | 1.54 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -1.25456 | 0.505479 | air | 8 in the patent, asphere |
| 10 | -1.35843 | 0.370323 | 1.53 / 55.6 | 9 in the patent, element 5, asphere |
| 11 | 5.572868 | 0.3 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.51 | 11 in the patent, cover glass |
| 13 | infinity | 0.338933 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.39206 | -0.02109 | 0.136323 | -0.37381 | 0.236975 | 1.496053 | -5.75625 | 9.948582 | -8.64525 | 3.023064 |
| 3 | -81.0571 | -0.14217 | 0.149877 | 0.033171 | -0.91181 | -0.08491 | 4.208622 | 2.144105 | -13.1916 | 8.541888 |
| 4 | 0 | -0.1359 | 0.481958 | -1.04684 | 0.410585 | 1.376978 | 0.66312 | -2.21877 | 0.020723 | 0.768906 |
| 5 | 6.204578 | -0.0273 | 0.20896 | -0.41393 | 0.709261 | -1.25275 | 0.233429 | 5.370508 | -9.89845 | 5.707015 |
| 6 | 0.690906 | -0.17739 | 0.080799 | 0.2349 | -1.40717 | 2.853683 | -1.88136 | -2.19131 | 4.210459 | -1.95797 |
| 7 | 0 | -0.16342 | 0.133151 | -0.18726 | 0.1456 | -0.06085 | 0.096963 | -0.15236 | 0.100958 | -0.02411 |
| 8 | -6.35652 | -0.11724 | 0.100143 | -0.07307 | 0.007872 | -0.00965 | 0.01347 | 0.008068 | -0.0088 | 0.001694 |
| 9 | -0.55694 | 0.055402 | 0.030638 | 0.002734 | -0.00167 | 2.43e-05 | -0.0004 | -6.1e-05 | 0.000125 | -2.1e-05 |
| 10 | -0.74975 | 0.086011 | -0.00566 | 0.000209 | 6.94e-05 | -8.5e-06 | -9.3e-07 | 4.59e-07 | -4.5e-08 | 1.76e-09 |
| 11 | 2.47542 | -0.05458 | 0.013861 | -0.00328 | 0.000357 | -4.9e-06 | -2.5e-06 | -3.1e-07 | 1.43e-07 | -1e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.338933 | mm | 0.057 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The stop is a row of its own in front of the lens in the patent, 0.04 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
