# Camera lens, 12 elements, 57.57 to 57 mm, f/1.43 to 1.44

- lens: US11609410B2/embodiment-1
- source: US11609410B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 57.57 to 57
- f_number: 1.43 to 1.44
- half_field_deg: 20.6 to 20.79
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system, optical apparatus, and
image pickup apparatus". It has 12 elements and one aspheric surface. The focal length is 57.57 to
57 mm at f/1.43 to 1.44, with a half field of 20.6 to 20.79 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d14 | d23 |
|---|---|---|---|---|---|---|
| 1 | 57.57 | 1.43 | 20.6 | 5.33 | 11.03 | 40.435433 |
| 2 | 57.89 | 1.44 | 20.49 | 4.72 | 11.79 | 40.28165 |
| 3 | 57 | 1.44 | 20.79 | 6.44 | 9.65 | 40.710481 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.117 | 8.54 | 1.83481 / 42.7 | element 1 |
| 2 | 529.326 | 2.85 | air |  |
| 3 | 567.053 | 2.5 | 1.53172 / 48.8 | element 2 |
| 4 | 38.089 | 14.65 | air |  |
| 5 | -57.716 | 2.5 | 1.68948 / 31 | element 3 |
| 6 | 100.195 | 8.53 | air |  |
| 7 | 129.031 | 8.39 | 1.7725 / 49.6 | element 4 |
| 8 | -72.534 | d8 | air |  |
| 9 | 220.348 | 3.52 | 1.8081 / 22.8 | element 5 |
| 10 | -939.941 | 0.42 | air |  |
| 11 | 36.216 | 10 | 1.816 / 46.6 | element 6 |
| 12 | 829.783 | 3 | 1.72047 / 34.7 | element 7 |
| 13 | 28.894 | 9.25 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -32.944 | 1.8 | 1.65412 / 39.7 | element 8 |
| 16 | 95.642 | 0 | air |  |
| 17 | 53.37 | 7.95 | 1.816 / 46.6 | element 9 |
| 18 | -50.351 | 2.61 | air |  |
| 19 | -55.805 | 5.99 | 1.59522 / 67.7 | element 10 |
| 20 | -28.239 | 1.8 | 1.69895 / 30.1 | element 11 |
| 21 | -174.528 | 3.11 | air |  |
| 22 | 105.03 | 5.85 | 1.7725 / 49.5 | element 12 |
| 23 | -67.535 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 23 | 0 | 4.52438E-06 | -5.73009E-10 | 4.20022E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.57 | mm | 0.23 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 57.89 | mm | 0.232 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 57 | mm | 0.5 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40.43 | mm | 0.16172 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.27 | mm | 0.16108 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.7 | mm | 0.1628 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The three positions are the modes 1 to 3 of the patent, with different spherical aberration. All
  are for an object at infinity.
