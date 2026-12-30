# Zoom lens, 8 elements, 39.3 to 122.25 mm, f/5.6 to 12.8

- lens: US6608970B1/lens-table-2
- source: US6608970B1
- example: Numerical data 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.3 to 122.25
- f_number: 5.6 to 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system and camera using the
same". It has 8 elements and 2 aspheric surfaces. The focal length is 39.3 to 122.25 mm at f/5.6 to
12.8. The table gives 3 positions.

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

| position | focal length | F-number | d9 | d15 |
|---|---|---|---|---|
| 1 | 39.3 | 5.6 | 11.7 | 8.670493 |
| 2 | 69.3 | 8 | 5.37 | 32.1032 |
| 3 | 122.25 | 12.8 | 1.78 | 73.42458 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.4636 | 2.0867 | 1.651 / 56.16 | element 1 |
| 2 | 67.6527 | 1.4926 | air |  |
| 3 | -17.5956 | 2.1224 | 1.83481 / 42.72 | element 2 |
| 4 | 15.0282 | 3.5931 | 1.48749 / 70.23 | element 3 |
| 5 | -17.2065 | 1.1723 | air |  |
| 6 | 30.3666 | 1.2995 | 1.804 / 46.57 | element 4 |
| 7 | 16.8734 | 3.5915 | 1.54814 / 45.79 | element 5 |
| 8 | -16.1815 | 1 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -177.7449 | 2.5999 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 203.1547 | 0.3492 | air | asphere |
| 12 | 48.5 | 1.9752 | 1.5927 / 35.31 | element 7 |
| 13 | 284.6343 | 4.9357 | air |  |
| 14 | -10.6981 | 1.7867 | 1.734 / 51.47 | element 8 |
| 15 | -50.6583 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | 7.101E-05 | -1.6049E-07 | 2.6141E-08 | -6.7347E-10 | 4.2686E-12 |
| 11 | 0 | 1.6346E-05 | -7.1488E-07 | 1.4268E-08 | -1.9005E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.3 | mm | 0.157 | printed | Numerical data 2 in text.md |
| f_2 | focal length | position 2 | 69.3 | mm | 0.277 | printed | Numerical data 2 in text.md |
| f_3 | focal length | position 3 | 122.25 | mm | 0.489 | printed | Numerical data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image height follows from Table 1 of the patent, where a space is divided by it (D12 / h). It
  is that of 35 mm film.
- r15 is printed as -58.6583. Used here: -50.6583. With it the three printed focal lengths, the
  focal length of the second group and the total length of Table 1 follow. With the printed number
  the longest focal length would be 143 mm instead of 122.25 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
