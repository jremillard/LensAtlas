# Zoom lens, 13 elements, 12.3 to 23.3 mm, f/4

- lens: US7365916B2/example-2
- source: US7365916B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.3 to 23.3
- f_number: 4
- half_field_deg: 49.4 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Aspherical lens and optical instrument using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 12.3 to 23.3 mm at f/4, with
a half field of 49.4 to 31 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d21 |
|---|---|---|---|---|---|
| 1 | 12.3 | 4 | 49.4 | 25.878 | 37.96849 |
| 2 | 18 | 4 | not given | 9.804 | 48.369491 |
| 3 | 23.3 | 4 | 31 | 1.914 | 58.029147 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.092 | 2 | 1.74443 / 49.55 | element 1, asphere |
| 2 | 19.627 | 0.03 | 1.55389 / 38.09 | element 2, asphere |
| 3 | 19.627 | 16.65 | air | asphere |
| 4 | 242.623 | 5 | 1.58144 / 40.75 | element 3 |
| 5 | -65.892 | 1.5 | 1.7725 / 49.61 | element 4 |
| 6 | 16.1 | 0.1 | 1.55389 / 38.09 | element 5 |
| 7 | 16.226 | 4.8 | air | asphere |
| 8 | 23.329 | 4 | 1.7552 / 27.51 | element 6 |
| 9 | 94.104 | d9 | air |  |
| 10 | 30.681 | 0.9 | 1.741 / 52.67 | element 7 |
| 11 | 16.891 | 3 | 1.54814 / 45.79 | element 8 |
| 12 | -82.956 | 3.43 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -4845.745 | 9 | 1.49782 / 82.52 | element 9 |
| 15 | -11.96 | 1.35 | 1.804 / 46.58 | element 10 |
| 16 | -24.952 | 6.95 | air |  |
| 17 | 774.899 | 0.9 | 1.8044 / 39.59 | element 11 |
| 18 | 20.088 | 6.5 | 1.49782 / 82.52 | element 12 |
| 19 | -15.314 | 1 | air |  |
| 20 | -19.829 | 2 | 1.60602 / 57.44 | element 13, asphere |
| 21 | -23.826 | d21 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | -14.9624 | 0 | 7.0386E-07 | 1.2342E-10 | 2.3507E-13 | 4.7875E-16 | 1.3662E-19 | 0 |
| 2 | -1.6055 | 2.6968E-05 | -4.777E-06 | -3.1245E-09 | 1.2368E-12 | 3.3971E-15 | 1.6057E-17 | 4.1171E-21 |
| 3 | -1.6055 | 2.6968E-05 | -4.777E-06 | -3.1245E-09 | 1.2368E-12 | 3.3971E-15 | 1.6057E-17 | 4.1171E-21 |
| 7 | -0.6586 | 2.5582E-05 | 3.6794E-05 | -6.9701E-08 | 7.1618E-10 | -3.182E-12 | 1.9011E-17 | 3.2012E-18 |
| 20 | 0.4732 | 3.7935E-06 | -3.8764E-06 | -6.0202E-08 | -9.0241E-10 | -1.9062E-12 | 0 | 0 |
| 21 | -0.3597 | -8.1158E-07 | -1.9195E-06 | -7.6231E-08 | -3.7054E-10 | -4.0392E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.966 | mm | 0.152 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18 | mm | 0.072 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.367 | mm | 0.193 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 58.026 | mm | 0.232 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
