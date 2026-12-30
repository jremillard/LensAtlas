# Camera lens, 10 elements, 100 mm, f/1.4

- lens: US4770512A/embodiment-3
- source: US4770512A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.4
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture ratio wide-angle
photographic lens system". It has 10 elements and one aspheric surface. The focal length is 100 mm
at f/1.4, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 164.1239 | 8.9717 | 1.60311 / 60.7 | element 1 |
| 2 | 73.3433 | 41.1573 | air |  |
| 3 | 932.0756 | 13.805 | 1.58267 / 46.33 | element 2 |
| 4 | -295.9703 | 6.9013 | air |  |
| 5 | 213.313 | 12.8309 | 1.80518 / 25.43 | element 3 |
| 6 | 237.4965 | 3.6139 | 1.49831 / 65.03 | element 4 |
| 7 | 86.9413 | 29.8399 | air |  |
| 8 | 95.4424 | 34.509 | 1.6425 / 58.37 | element 5 |
| 9 | -142.9065 | 1.7284 | air |  |
| 10 | infinity | 5.4955 | air | stop |
| 11 | 413.2088 | 2.9224 | 1.58904 / 53.2 | element 6 |
| 12 | 88.1594 | 23.2212 | air |  |
| 13 | -53.4586 | 6.6922 | 1.504 / 52 | element 7 |
| 14 | -98.7747 | 5.5373 | air | asphere |
| 15 | -82.0987 | 4.0442 | 1.84666 / 23.88 | element 8 |
| 16 | 340.9848 | 25.2433 | 1.7725 / 49.66 | element 9 |
| 17 | -78.4058 | 0.3451 | air |  |
| 18 | 1532.1063 | 18.9786 | 1.7725 / 49.66 | element 10 |
| 19 | -111.1287 | 130.761019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 8.8692E-07 | 2.2057E-10 | -1.0552E-13 | 3.1757E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_I | focal length of the first lens group | surfaces 1 to 4 | -764.207 | mm | 6.11 | printed | lens table of Embodiment 3 in text.md |
| f_In | focal length of its negative lens | surfaces 1 and 2 | -228.348 | mm | 1.83 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
- Aperture: f/1.4 is the aperture that the text names for the invention as a whole.
- Field: half of the 75 degrees that the text names for the invention as a whole.
