# Zoom lens, 10 elements, 1 to 1.5 mm, f/3.5

- lens: US4153339A/example-3
- source: US4153339A
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.5
- f_number: 3.5
- half_field_deg: 42 to 31
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 1.5 mm at f/3.5, with a half field of 42 to 31 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2056 behind surface 13, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d19 |
|---|---|---|---|---|---|
| 1 | 1 | 3.5 | 42 | 0.8279 | 1.539854 |
| 2 | 1.2 | 3.5 | 37 | 0.4154 | 1.718097 |
| 3 | 1.5 | 3.5 | 31 | 0.0042 | 1.984475 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.3842 | 0.0958 | 1.72342 / 38 | element 1, asphere |
| 2 | 1.2118 | 0.5087 | air |  |
| 3 | 10.0526 | 0.2553 | 1.61293 / 37 | element 2 |
| 4 | -4.0175 | 0.0772 | air |  |
| 5 | -4.4334 | 0.0833 | 1.7725 / 49.6 | element 3 |
| 6 | 1.0323 | 0.2002 | 1.71736 / 29.5 | element 4 |
| 7 | 1.2096 | 0.2483 | air |  |
| 8 | 1.5448 | 0.1931 | 1.64769 / 33.8 | element 5 |
| 9 | 25.0021 | d9 | air |  |
| 10 | 3.8104 | 0.1032 | 1.60729 / 59.4 | element 6 |
| 11 | -4.5371 | 0.0042 | air |  |
| 12 | 1.0844 | 0.176 | 1.60311 / 60.7 | element 7 |
| 13 | 2.3253 | 0.2681 | air |  |
| 14 | 1.4084 | 0.2059 | 1.60311 / 60.7 | element 8 |
| 15 | -5.2219 | 0.0976 | air |  |
| 16 | -1.2283 | 0.0625 | 1.80518 / 25.4 | element 9 |
| 17 | 1.1653 | 0.1039 | air |  |
| 18 | 93.5756 | 0.1327 | 1.70154 / 41.1 | element 10, asphere |
| 19 | -0.8593 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.987E-02 | 1.091E-03 |
| 18 | 0 | -9.839E-02 | -4.902E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.5 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 1.5 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The constants of the two aspheres are only in the pictures of the patent. They were read from page
  16 of the PDF. The half field of the middle position is from Fig. 7B.
