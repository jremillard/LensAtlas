# Camera lens, 6 elements, 24.5 mm, f/2.88

- lens: US11448856B2/master-lens
- source: US11448856B2
- example: Master lens, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.5
- f_number: 2.88
- half_field_deg: 29.14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Converter lens, interchangeable lens, and
image pickup apparatus". It has 6 elements and one aspheric surface. The focal length is 24.5 mm at
f/2.88, with a half field of 29.14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.706 | 2.83 | 1.91082 / 35.3 | element 1 |
| 2 | 63.184 | 0.25 | air |  |
| 3 | 22.266 | 0.9 | 1.48749 / 70.2 | element 2 |
| 4 | 7.213 | 4 | air |  |
| 5 | infinity | 3.26 | air | stop |
| 6 | infinity | 3.24 | air |  |
| 7 | -16.321 | 4.82 | 1.6968 / 55.5 | element 3 |
| 8 | -8.4 | 0.8 | 1.8061 / 33.3 | element 4 |
| 9 | -36.438 | 0.2 | air |  |
| 10 | 227.537 | 4.39 | 1.59522 / 67.7 | element 5 |
| 11 | -15.547 | 0.9 | air |  |
| 12 | -34.842 | 3.55 | 1.58313 / 59.4 | element 6, asphere |
| 13 | -15.035 | 35.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 12 | 0 | -5.24174E-05 | 5.25723E-08 | -3.53661E-09 | 3.36031E-11 | -1.48386E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.5 | mm | 0.098 | printed | lens table of Master lens in text.md |
| bf | paraxial focus from the last surface of the table |  | 35.68 | mm | 0.143 | printed | lens table of Master lens in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is the master lens in front of the six converter lenses of the patent. Surface 5 is a second
  stop against stray light.
