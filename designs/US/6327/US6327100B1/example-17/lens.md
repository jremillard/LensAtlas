# Zoom lens, 8 elements, 38.368 to 102.5 mm, f/4.11 to 8.95

- lens: US6327100B1/example-17
- source: US6327100B1
- example: Example 17, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.368 to 102.5
- f_number: 4.11 to 8.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 8 elements and 4
aspheric surfaces. The focal length is 38.368 to 102.5 mm at f/4.11 to 8.95. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 38.368 | 4.113 | not given | 2 | 0.73252 | 7.7642 | 7.06793 |
| 2 | 71 | 6.428 | not given | 7.90736 | 0.37 | 3.07868 | 26.485546 |
| 3 | 102.5 | 8.945 | not given | 10.30299 | 0.7 | 1.1 | 44.691012 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.5582 | 2.75 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 122.2804 | 0.1 | air |  |
| 3 | 115.5311 | 1 | 1.8044 / 39.59 | element 2 |
| 4 | 29.4402 | d4 | air |  |
| 5 | -17.5941 | 0.8015 | 1.48749 / 70.23 | element 3 |
| 6 | -63.5759 | 0.8436 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 16.2511 | 3.6484 | 1.84666 / 23.78 | element 4 |
| 9 | 9.1743 | 4.2921 | 1.57099 / 50.8 | element 5 |
| 10 | -17.3932 | d10 | air | asphere |
| 11 | -11.8105 | 1.1 | 1.7725 / 49.6 | element 6, asphere |
| 12 | 1282.9495 | 1.0777 | air |  |
| 13 | -56.9184 | 3.62 | 1.84666 / 23.78 | element 7 |
| 14 | -16.7949 | 0.77 | air |  |
| 15 | -12.6636 | 1.5 | 1.788 / 47.37 | element 8, asphere |
| 16 | -31.2231 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.5218E-06 | -1.043E-07 | 1.5627E-09 | -1.1766E-11 |
| 10 | 0 | 1.2323E-04 | -4.6225E-08 | 1.2523E-08 | -3.524E-10 |
| 11 | 0 | 3.1603E-05 | -1.2912E-07 | 1.2697E-08 | -3.6932E-10 |
| 15 | 0 | 5.8265E-05 | 3.6115E-07 | -2.0809E-09 | 3.7992E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.368 | mm | 0.153 | printed | lens table of Example 17 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.068 | mm | 0.0283 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 71 | mm | 0.284 | printed | lens table of Example 17 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.485 | mm | 0.106 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | lens table of Example 17 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 44.69 | mm | 0.179 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
