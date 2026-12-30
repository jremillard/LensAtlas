# Zoom lens, 8 elements, 39 to 195.01 mm, f/4.12 to 8.71

- lens: US6002529A/embodiment-2
- source: US6002529A
- example: Second Embodiment in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 195.01
- f_number: 4.12 to 8.71
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 6
aspheric surfaces. The focal length is 39 to 195.01 mm at f/4.12 to 8.71. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.12 | 2.742 | 12 | 21.549 | 6.551014 |
| 2 | 87.31 | 7 | 19.626 | 10.5 | 10.633 | 30.95918 |
| 3 | 195.01 | 8.71 | 33.566 | 4.5 | 2.5 | 72.07457 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.064 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 30.102 | 0.5 | air | asphere |
| 3 | 26.34 | 4.9 | 1.5168 / 64.2 | element 2 |
| 4 | -1163.833 | d4 | air |  |
| 5 | -105.313 | 1.4 | 1.7545 / 51.57 | element 3, asphere |
| 6 | 12.996 | 0.5 | air |  |
| 7 | 13.123 | 4.1 | 1.7552 / 27.51 | element 4 |
| 8 | 36.601 | d8 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 20.886 | 1.735 | 1.84666 / 23.82 | element 5 |
| 11 | 13.193 | 0.2 | air |  |
| 12 | 13.193 | 4.7 | 1.51728 / 69.43 | element 6 |
| 13 | -19.865 | d13 | air | asphere |
| 14 | -30.109 | 3.7 | 1.84666 / 23.82 | element 7, asphere |
| 15 | -20.094 | 3.3 | air | asphere |
| 16 | -13.145 | 1.302 | 1.6968 / 56.47 | element 8 |
| 17 | 228.995 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.9025647E-07 | 1.4043025E-08 | -1.9049568E-10 | 1.18575E-12 | -2.5822737E-15 |
| 5 | 0 | -4.51022E-06 | 3.441499E-08 | 4.2514041E-10 | -3.4989518E-12 | -2.7882475E-15 |
| 8 | 0 | 1.4290715E-05 | 1.3326128E-07 | 3.8655876E-09 | -5.5498264E-12 | -3.3422664E-13 |
| 13 | 0 | 1.6902968E-05 | 7.3362471E-07 | -1.8938922E-08 | 2.3201377E-10 | 1.1198367E-13 |
| 14 | 0 | -1.5570861E-05 | 1.9006259E-07 | 7.2384221E-09 | -3.9306751E-11 | -2.0043219E-13 |
| 15 | 0 | -3.5603483E-05 | -1.2213908E-07 | 7.3230932E-09 | -9.1360676E-12 | -2.8504659E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Second Embodiment in text.md |
| f_2 | focal length | position 2 | 87.31 | mm | 0.349 | printed | Second Embodiment in text.md |
| f_3 | focal length | position 3 | 195.01 | mm | 0.78 | printed | Second Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints the back focal length at the wide end divided by half the
  picture diagonal, 0.30; with the back focal length of the table this is the picture of 35 mm film.
- The table was read by an AI from the text of the patent and traced before it was taken.
