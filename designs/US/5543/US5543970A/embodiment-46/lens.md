# Zoom lens, 8 elements, 37.9 to 6.7 mm, f/2.41 to 2.06

- lens: US5543970A/embodiment-46
- source: US5543970A
- example: Embodiment 46, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 6.7
- f_number: 2.41 to 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 4 aspheric surfaces. The focal length is 37.9 to 6.7 mm at f/2.41 to 2.06. The table gives 3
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

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 2.408 | not given | 17.152 | 1 | 2.5 | 0.4 | 5.5 | 0.208264 |
| 2 | 15 | 2.353 | not given | 9.501 | 8.651 | 2.187 | 2.713 | 3.5 | 0.205236 |
| 3 | 6.7 | 2.06 | not given | 1.5 | 16.652 | 3.294 | 3.606 | 1.5 | 0.205316 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.494 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 12.669 | 0.8 | air |  |
| 3 | 13.442 | 4.5 | 1.6968 / 56.47 | element 2 |
| 4 | 248.42 | d4 | air | asphere |
| 5 | -75.493 | 0.9 | 1.7725 / 49.77 | element 3 |
| 6 | 6.45 | 3 | air |  |
| 7 | 345.541 | 2.5 | 1.8335 / 21 | element 4 |
| 8 | -29.852 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 18.002 | 1.5 | 1.6968 / 56.47 | element 5 |
| 11 | -42.705 | 1.3 | air | asphere |
| 12 | 48.229 | 0.9 | 1.84666 / 23.82 | element 6 |
| 13 | 10.189 | 4 | 1.6968 / 56.47 | element 7 |
| 14 | -8.456 | d14 | air | asphere |
| 15 | 100 | 0.9 | 1.7725 / 49.77 | element 8 |
| 16 | 8.771 | d16 | air |  |
| 17 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.4437E-06 | -1.9202E-08 | 8.9387E-11 | 1.1981E-12 | -3.8261E-14 |
| 8 | 0 | -1.9006E-04 | -4.4715E-06 | 1.6589E-07 | -9.5426E-10 | -2.1443E-10 |
| 11 | 0 | 4.4701E-04 | 4.6063E-06 | 3.6029E-08 | 5.2327E-09 | 3.7521E-11 |
| 14 | 0 | 1.9113E-04 | -6.8146E-07 | -1.0682E-07 | -8.7764E-10 | 1.2303E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 46 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Embodiment 46 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 46 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
