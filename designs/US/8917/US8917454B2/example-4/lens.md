# Zoom lens, 5 elements, 6.9 to 19.52 mm, f/3.93 to 6.55

- lens: US8917454B2/example-4
- source: US8917454B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.9 to 19.52
- f_number: 3.93 to 6.55
- half_field_deg: 31.28 to 11.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 7 aspheric surfaces. The focal length is 6.9 to 19.52 mm at f/3.93 to 6.55, with a half
field of 31.28 to 11.62 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 6.9 | 3.93 | 31.28 | 15.33 | 8.33 |
| 2 | 19.52 | 6.55 | 11.615 | 1.12 | 20.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.0325 | 1.1 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 3 | air | asphere |
| 3 | 7.9801 | 1.55 | 1.63355 / 23.6 | element 2, asphere |
| 4 | 8.9318 | d4 | air | asphere |
| 5 | infinity | 0.44 | air | stop |
| 6 | 8.3631 | 1.3 | 1.53389 / 56 | element 3, asphere |
| 7 | -1633.0529 | 2 | air |  |
| 8 | 110.5807 | 0.8 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 8.9873 | 0.4 | air | asphere |
| 10 | 32.2904 | 1.5 | 1.53389 / 56 | element 5 |
| 11 | -7.1849 | d11 | air |  |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 6.98 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.9019876 | 2.3283676E-03 | 2.7428986E-03 | -1.3502676E-04 | -1.855253E-04 | 3.8569484E-05 | -2.906901E-06 | -6.4751287E-08 |
| 2 | 0.119439 | 3.4022532E-03 | 3.7297971E-03 | -1.0396162E-03 | 5.5289941E-04 | -1.3489087E-04 | -1.254561E-06 | 2.8789255E-06 |
| 3 | 0.2841888 | 1.2065872E-04 | -4.8507108E-04 | 1.0928149E-05 | 5.0455929E-06 | -1.0756927E-06 | -1.5939976E-06 | 1.0739339E-07 |
| 4 | -0.3265971 | -6.9519228E-04 | -2.0784348E-05 | -5.7245186E-04 | 1.6187626E-04 | -2.8483954E-05 | 2.5837546E-06 | -1.7783149E-07 |
| 6 | -10.9999908 | -4.3200052E-04 | 2.8595637E-03 | -8.4684731E-04 | 1.1431224E-04 | 1.5203758E-08 | -7.9369744E-07 | -2.597387E-06 |
| 8 | 5.888774 | 3.6008318E-03 | -5.9959424E-03 | 3.1600517E-03 | -3.821061E-04 | -1.7769514E-04 | -2.1218006E-06 | 2.7972846E-05 |
| 9 | -7.1954444 | 3.3077721E-03 | -4.1002248E-03 | 2.7712878E-03 | -4.5136445E-04 | -1.1089853E-04 | 1.2886733E-05 | 1.1016579E-05 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 4.8487798E-08 | -6.0302197E-09 | 2.2558591E-10 |
| 2 | 1.0350011E-07 | -2.9037285E-08 | -7.7561063E-09 |
| 3 | 3.6806068E-08 | 0 | 0 |
| 4 | -8.4141652E-09 | 2.1024668E-09 | 1.4432385E-09 |
| 6 | 6.2278844E-07 | 0 | 0 |
| 8 | -4.550983E-06 | 0 | 0 |
| 9 | -1.86654E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 19.52 | mm | 0.0781 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
