# Zoom lens, 16 elements, 8.5 to 170 mm, f/1.25 to 2.77

- lens: US6674581B2/embodiment-1-lens-table-5
- source: US6674581B2
- example: Embodiment 1 lens table 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 8.5 to 170
- f_number: 1.25 to 2.77
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 16 elements with
spherical surfaces only. The focal length is 8.5 to 170 mm at f/1.25 to 2.77. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d14 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 8.5 | 1.25 | not given | 0.94 | 69.425 | 16.546 | -0.001685 |
| 2 | 170 | 2.77 | not given | 72.842 | 10.112 | 3.956 | -0.000135 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.29 | 2.349 | 1.81264 / 25.2 | element 1 |
| 2 | 72.924 | 9.659 | 1.62286 / 60.1 | element 2 |
| 3 | -938.197 | 0.113 | air |  |
| 4 | 70.662 | 6.154 | 1.71615 / 53.7 | element 3 |
| 5 | 187.327 | d5 | air |  |
| 6 | 90.817 | 1.315 | 1.7762 / 49.3 | element 4 |
| 7 | 15.406 | 7.137 | air |  |
| 8 | -67.225 | 1.128 | 1.7762 / 49.3 | element 5 |
| 9 | 67.225 | 0.047 | air |  |
| 10 | 27.985 | 3.655 | 1.81264 / 25.2 | element 6 |
| 11 | 104.837 | d11 | air |  |
| 12 | -34.417 | 1.128 | 1.8081 / 46.3 | element 7 |
| 13 | 62.455 | 2.575 | 1.81264 / 25.2 | element 8 |
| 14 | -333.098 | d14 | air |  |
| 15 | infinity | 2.509 | air | stop |
| 16 | infinity | 7.874 | 1.62286 / 60.1 | element 9 |
| 17 | -38.838 | 0.263 | air |  |
| 18 | 136.253 | 4.557 | 1.51872 / 64 | element 10 |
| 19 | -136.253 | 0.113 | air |  |
| 20 | 55.611 | 11.632 | 1.48914 / 70.2 | element 11 |
| 21 | -32.03 | 1.503 | 1.80922 / 39.3 | element 12 |
| 22 | 125.415 | 6.013 | air |  |
| 23 | 27.815 | 9.518 | 1.62286 / 60.1 | element 13 |
| 24 | infinity | 0.132 | air |  |
| 25 | 27.019 | 7.536 | 1.48914 / 70.2 | element 14 |
| 26 | -169.992 | 1.503 | 1.80922 / 39.3 | element 15 |
| 27 | 15.559 | 10.167 | air |  |
| 28 | 38.291 | 4.764 | 1.62286 / 60.1 | element 16 |
| 29 | -38.291 | 19.213 | air |  |
| 30 | infinity | 5 | 1.51824 / 63.9 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.5 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| f_2 | focal length | position 2 | 170 | mm | 0.68 | printed | lens table of Embodiment 1 lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.085 | printed | lens table of Embodiment 1 lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated -0.00168515),
  `bf_2` (calculated -0.000134818). The patent means something else, or the number was misread.
