# Zoom lens, 8 elements, 5.06 mm, f/3.16

- lens: US7477455B2/example-4
- source: US7477455B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.06
- f_number: 3.16
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus". It has 8 elements and 6 aspheric surfaces. The focal length is 5.06 mm at f/3.16.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.074 | 0.8 | 2.0017 / 20.64 | element 1 |
| 2 | 29.126 | 0.1 | air |  |
| 3 | 22.139 | 2.59 | 1.76802 / 49.24 | element 2 |
| 4 | -78.668 | 0.64 | air | asphere |
| 5 | -25.718 | 0.87 | 1.883 / 40.76 | element 3, asphere |
| 6 | 5.522 | 1.79 | air | asphere |
| 7 | 10.009 | 2.14 | 1.94595 / 17.98 | element 4 |
| 8 | 26.958 | 11.04 | air |  |
| 9 | infinity | 1.56 | air | stop |
| 10 | 5.426 | 2.61 | 1.58913 / 61.14 | element 5, asphere |
| 11 | -11.325 | 0.1 | air | asphere |
| 12 | 6.525 | 1.54 | 1.6968 / 55.53 | element 6 |
| 13 | 23.505 | 0.8 | 2.00069 / 25.46 | element 7 |
| 14 | 3.652 | 2.77 | air |  |
| 15 | 14.723 | 2.07 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -65.589 | 2.6 | air |  |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.2422E-05 | 2.39631E-08 | -6.5821E-10 | 3.80349E-12 |
| 5 | 0.004 | 4.0351E-04 | -1.138E-05 | 1.76519E-07 | -9.01353E-10 |
| 6 | -0.098 | -1.95478E-04 | 1.6543E-05 | -2.04581E-06 | 3.1305E-08 |
| 10 | -0.062 | -7.09426E-04 | 1.45894E-05 | -1.51869E-06 | 3.20154E-07 |
| 11 | 0 | 7.97676E-04 | 3.43174E-05 | -2.71403E-06 | 4.90147E-07 |
| 15 | 0 | -3.5423E-05 | 1.63624E-05 | -6.0437E-07 | 9.1296E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.06 | mm | 0.0202 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 8, 14, 16 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
- The other settings are left out because their printed focal lengths do not follow from the printed
  spaces. No single digit explains it.
