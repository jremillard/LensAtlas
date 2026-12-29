# Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.85 to 2.45

- lens: US5296969A/example-3
- source: US5296969A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.85 to 2.45
- half_field_deg: 25.2 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system having a short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.85 to
2.45, with a half field of 25.2 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.85 | 25.2 | 0.9 | 17.768 | 5.271 | 4.668 | 1.169304 |
| 2 | 18.383 | 2.02 | 9.7 | 10.456 | 8.212 | 3.23 | 6.708 | 1.16981 |
| 3 | 50.44 | 2.45 | 3.6 | 17.368 | 1.3 | 8.438 | 1.5 | 1.170547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.2978 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | 20.381 | 4.3 | 1.56873 / 63.16 | element 2 |
| 3 | 803.606 | 0.15 | air |  |
| 4 | 23.6306 | 3 | 1.60311 / 60.7 | element 3 |
| 5 | 123.4602 | d5 | air |  |
| 6 | 122.5055 | 0.7 | 1.7725 / 49.66 | element 4 |
| 7 | 7.4413 | 2.8 | air |  |
| 8 | -9.9914 | 0.7 | 1.48749 / 70.2 | element 5 |
| 9 | 11.3732 | 1.95 | 1.84666 / 23.78 | element 6 |
| 10 | 81.6603 | d10 | air |  |
| 11 | infinity | 1.3 | air | stop |
| 12 | 6.3227 | 4.305 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -46.2743 | 0.15 | air |  |
| 14 | 12.9763 | 0.7 | 1.84666 / 23.78 | element 8 |
| 15 | 5.6762 | d15 | air |  |
| 16 | 10.1815 | 2.4 | 1.58913 / 61.18 | element 9, asphere |
| 17 | -65.9537 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.2184 | -2.9162E-04 | -5.7161E-06 | 8.6256E-08 | -3.76E-09 |
| 16 | -0.0206 | -1.2176E-04 | -1.6451E-06 | -1.7066E-07 | 8.9866E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 18.383 | mm | 0.0735 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
