# Zoom lens, 16 elements, 32.6 to 61.61 mm, f/4.12

- lens: US10191246B2/example-3
- source: US10191246B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.6 to 61.61
- f_number: 4.12
- half_field_deg: 39.9 to 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 5 aspheric surfaces. The focal length is 32.6 to 61.61 mm at f/4.12, with a half field
of 39.9 to 23.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d11 | d21 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 32.6 | 4.12 | 39.9 | 0.6 | 13.81 | 2.05 | 0.84 | -0.001893 |
| 2 | 44.82 | 4.12 | 30.7 | 7.73 | 6.47 | 3.61 | 10 | 0.003771 |
| 3 | 61.61 | 4.12 | 23.4 | 22.25 | 1.64 | 4.89 | 17.86 | -0.012781 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.3938 | 1.72 | 1.80809 / 22.76 | element 1 |
| 2 | 52.6478 | 7.8273 | 1.816 / 46.62 | element 2 |
| 3 | 171.4707 | d3 | air |  |
| 4 | 78.2969 | 1.35 | 1.83481 / 42.72 | element 3 |
| 5 | 19.696 | 0.4891 | 1.51876 / 54.04 | element 4 |
| 6 | 17.6341 | 12.2895 | air | asphere |
| 7 | -64.0293 | 1.5001 | 1.51633 / 64.24 | element 5 |
| 8 | 30.969 | 5.8748 | 1.85025 / 30.05 | element 6 |
| 9 | -209.7921 | 7.0952 | air |  |
| 10 | -39.8512 | 1.1991 | 1.691 / 54.82 | element 7 |
| 11 | -99.9983 | d11 | air |  |
| 12 | 22.3114 | 5.8954 | 1.43875 / 94.66 | element 8 |
| 13 | -48.0317 | 1.8992 | air |  |
| 14 | infinity | 4.0228 | air | stop |
| 15 | -230.3199 | 1.951 | 1.6935 / 53.2 | element 9, asphere |
| 16 | 330.6154 | 2.7008 | air | asphere |
| 17 | infinity | 1.3023 | 1.67003 / 47.2 | element 10 |
| 18 | 49.6665 | 3.1738 | air |  |
| 19 | 48.1815 | 1.5708 | 1.54814 / 45.82 | element 11 |
| 20 | 27.0037 | 8.0406 | 1.497 / 81.54 | element 12 |
| 21 | -20.6656 | d21 | air |  |
| 22 | 103.8955 | 3.6277 | 1.68893 / 31.08 | element 13, asphere |
| 23 | 46.2166 | 13.4004 | air | asphere |
| 24 | -18.0464 | 1.199 | 1.84666 / 23.78 | element 14 |
| 25 | -26.0713 | d25 | air |  |
| 26 | -71.2852 | 6.6206 | 1.9165 / 31.6 | element 15 |
| 27 | -33.7128 | 1.52 | 1.62374 / 47.05 | element 16 |
| 28 | -48.8675 | 26.1877 | air |  |
| 29 | infinity | 3.25 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 6 | -0.35524404 | 1.9908898E-06 | -2.6062407E-06 | 4.5548026E-07 | -2.6870994E-08 | -6.6123735E-10 | -1.0407282E-10 | 3.7136485E-11 |
| 15 | -0.57603435 | -4.1444177E-05 | -3.4962935E-06 | 7.933518E-07 | 2.3356288E-08 | -2.6435804E-08 | 4.6300756E-09 | -6.5923157E-10 |
| 16 | -6.0000093 | -3.1212912E-06 | -3.5953566E-06 | 6.626447E-07 | 1.407121E-07 | -4.5261023E-08 | 3.7424065E-09 | 1.1695103E-10 |
| 22 | -3.5818511 | 1.8665106E-05 | -1.3532126E-06 | -5.6889112E-08 | 6.7679696E-08 | -8.2638203E-09 | 2.9543302E-10 | -2.4716584E-11 |
| 23 | -0.53698337 | 2.5495141E-05 | -2.4144079E-06 | 1.3941892E-07 | 7.5826871E-08 | -1.7056634E-08 | 1.4013598E-09 | 5.9819221E-12 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 6 | -7.5819443E-13 | -2.7560204E-13 | 1.7915198E-14 | 1.5535538E-16 | -4.0491705E-17 | 9.0377196E-19 |
| 15 | 9.8840296E-11 | -9.9292021E-12 | 3.4605812E-13 | 2.4889667E-14 | -2.579707E-15 | 6.4655099E-17 |
| 16 | -2.3606319E-11 | -1.4157985E-12 | 2.8996848E-13 | -1.0363258E-14 | -1.0382578E-16 | 7.1507559E-18 |
| 22 | 6.9289839E-12 | -4.7912538E-13 | -1.6101652E-14 | 3.3337263E-15 | -1.4565723E-16 | 2.1400512E-18 |
| 23 | -8.8541863E-12 | 1.3522051E-13 | 8.4623037E-14 | -8.1105175E-15 | 2.987284E-16 | -3.9917471E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.6 | mm | 0.13 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 44.82 | mm | 0.179 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 61.61 | mm | 0.246 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
