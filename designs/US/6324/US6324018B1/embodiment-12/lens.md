# Zoom lens, 16 elements, 28.987 to 241.855 mm, f/3.22 to 6.88

- lens: US6324018B1/embodiment-12
- source: US6324018B1
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.987 to 241.855
- f_number: 3.22 to 6.88
- half_field_deg: 38.2 to 5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.987 to 241.855 mm at f/3.22 to 6.88, with a half field
of 38.2 to 5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.987 | 3.217 | 38.2 | 0.901 | 19.931 | 12.035 | 37.660658 |
| 2 | 83.738 | 4.751 | 14 | 21.27 | 9.482 | 4.279 | 66.579616 |
| 3 | 241.855 | 6.876 | 5 | 36.37 | 1.3 | 0.9 | 103.748745 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.785 | 2.8 | 1.84666 / 23.78 | element 1 |
| 2 | 56.422 | 8.3 | 1.48749 / 70.23 | element 2 |
| 3 | -325.187 | 0.1 | air |  |
| 4 | 42.469 | 5.15 | 1.48749 / 70.23 | element 3 |
| 5 | 167.841 | d5 | air |  |
| 6 | 111.063 | 1.6 | 1.7725 / 49.6 | element 4 |
| 7 | 16.101 | 5 | air |  |
| 8 | -74.892 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 46.973 | 0.1 | air |  |
| 10 | 27.898 | 4.2 | 1.80518 / 25.42 | element 6 |
| 11 | -25.206 | 1 | 1.788 / 47.37 | element 7 |
| 12 | -367.346 | 1.52 | air |  |
| 13 | -26.653 | 1.2 | 1.816 / 46.62 | element 8 |
| 14 | -195.5 | d14 | air |  |
| 15 | infinity | 0.65 | air | stop |
| 16 | 60.8 | 4.2 | 1.497 / 81.54 | element 9 |
| 17 | -40.057 | 0.12 | air |  |
| 18 | 35.528 | 4.2 | 1.48749 / 70.23 | element 10 |
| 19 | -239.651 | 2 | air |  |
| 20 | -37.077 | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | -125.446 | d21 | air |  |
| 22 | 29.155 | 5 | 1.48749 / 70.23 | element 12, asphere |
| 23 | -133.855 | 4.055 | air |  |
| 24 | 250 | 1.65 | 1.7432 / 49.34 | element 13 |
| 25 | 58.886 | 0.524 | air |  |
| 26 | 69.851 | 4.2 | 1.52249 / 59.84 | element 14 |
| 27 | -117.719 | 0.15 | air |  |
| 28 | 41.707 | 4.3 | 1.53172 / 48.84 | element 15 |
| 29 | -120.492 | 2 | air |  |
| 30 | -34.717 | 1.5 | 1.816 / 46.62 | element 16, asphere |
| 31 | 149.827 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 5.2471E-06 | 2.0033E-08 | -9.4788E-11 | 3.9964E-13 |
| 30 | 0 | -2.2126E-05 | -2.476E-08 | -7.5236E-11 | 1.7118E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.987 | mm | 0.116 | printed | lens table of Embodiment 12 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.659 | mm | 0.151 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 83.738 | mm | 0.335 | printed | lens table of Embodiment 12 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.659 | mm | 0.151 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 241.855 | mm | 0.967 | printed | lens table of Embodiment 12 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 37.659 | mm | 0.151 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 66.5796),
  `bf_3` (calculated 103.749). The patent means something else, or the number was misread.
