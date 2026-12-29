# Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.85 to 2.39

- lens: US5189558A/embodiment-16
- source: US5189558A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.85 to 2.39
- half_field_deg: 25.18 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.85 to
2.39, with a half field of 25.18 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.85 | 25.18 | 0.7 | 17.193 | 4.719 | 5.356 |
| 2 | 18.38 | 2.02 | 9.72 | 9.744 | 8.149 | 2.984 | 7.091 |
| 3 | 50.44 | 2.39 | 3.57 | 16.493 | 1.4 | 8.574 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.955 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 22.9987 | 4.25 | 1.56873 / 63.16 | element 2 |
| 3 | -279.6634 | 0.15 | air |  |
| 4 | 21.3776 | 3.25 | 1.60311 / 60.7 | element 3 |
| 5 | 94.2597 | d5 | air |  |
| 6 | 204.4263 | 0.9 | 1.6968 / 55.52 | element 4 |
| 7 | 7.7743 | 2.8 | air |  |
| 8 | -12.6764 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 11.2751 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 68.6575 | d10 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 6.52 | 3.6 | 1.6968 / 55.52 | element 7, asphere |
| 13 | 173.1581 | 0.15 | air |  |
| 14 | 15.0584 | 0.8 | 1.84666 / 23.78 | element 8 |
| 15 | 5.6605 | d15 | air |  |
| 16 | 10.5785 | 2.55 | 1.58913 / 60.97 | element 9, asphere |
| 17 | -26.8865 | d17 | air |  |
| 18 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 19 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 22 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.0923E-04 | -6.9943E-07 | -2.4097E-07 |
| 16 | 0 | -1.4135E-04 | -5.1072E-06 | 1.218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 18.38 | mm | 0.0735 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
