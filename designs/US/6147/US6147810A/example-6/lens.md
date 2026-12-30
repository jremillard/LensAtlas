# Zoom lens, 20 elements, 29.01 to 293.8 mm, f/3.71 to 5.85

- lens: US6147810A/example-6
- source: US6147810A
- example: Example 6 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.01 to 293.8
- f_number: 3.71 to 5.85
- half_field_deg: 36.7 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having focusing subunit in second
lens unit and optical apparatus equipped with the same". It has 20 elements and 2 aspheric surfaces.
The focal length is 29.01 to 293.8 mm at f/3.71 to 5.85, with a half field of 36.7 to 4.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 | d15 | d16 | d22 | d25 | d33 | d37 | d38 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.01 | 3.71 | 36.7 | 1 | 8.15 | 11.01 | 15.03 | 1.3 | 19.33 | 1.95 | 3.51 | 42.04274 |
| 2 | 68.17 | not given | not given | 24.53 | 11.88 | 6.03 | 10.57 | 6 | 9.86 | 2.52 | 18.51 | 42.00468 |
| 3 | 293.8 | 5.85 | 4.2 | 49.47 | 14.2 | 1.04 | 1.18 | 10.71 | 0.48 | 7.63 | 33.79 | 41.97232 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.319 | 2.9 | 1.846658 / 23.9 | element 1 |
| 2 | 88.512 | 0.83 | air |  |
| 3 | 93.306 | 9.51 | 1.5924 / 68.3 | element 2 |
| 4 | -239.268 | 0.15 | air |  |
| 5 | 55.594 | 5.49 | 1.729157 / 54.7 | element 3 |
| 6 | 117.057 | d6 | air |  |
| 7 | 115.092 | 1.5 | 1.804 / 46.6 | element 4 |
| 8 | 20.275 | d8 | air |  |
| 9 | -39.253 | 1.76 | 1.805181 / 25.4 | element 5 |
| 10 | -31.927 | 1 | 1.882997 / 40.8 | element 6 |
| 11 | 86.386 | 0.15 | air |  |
| 12 | 49.417 | 4.45 | 1.84666 / 23.8 | element 7 |
| 13 | -35.125 | 0.08 | air |  |
| 14 | -35.387 | 1.1 | 1.882997 / 40.8 | element 8 |
| 15 | 111.411 | d15 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | infinity | 0 | air | stop |
| 18 | 51.158 | 4.34 | 1.603112 / 60.7 | element 9 |
| 19 | -58.489 | 0.15 | air | asphere |
| 20 | 41.917 | 6.96 | 1.696797 / 55.5 | element 10 |
| 21 | -21.065 | 1.15 | 2.02204 / 29.1 | element 11 |
| 22 | -115.329 | d22 | air |  |
| 23 | -83.13 | 4.38 | 1.84666 / 23.8 | element 12 |
| 24 | -17.289 | 1.1 | 1.834807 / 42.7 | element 13 |
| 25 | 61.631 | d25 | air |  |
| 26 | 47.886 | 1.5 | 1.72825 / 28.5 | element 14 |
| 27 | 26.482 | 7.17 | 1.603112 / 60.7 | element 15 |
| 28 | -85.988 | 0.15 | air |  |
| 29 | 188.993 | 4.65 | 1.51633 / 64.2 | element 16 |
| 30 | -44.991 | 0.15 | air | asphere |
| 31 | 48.83 | 7.4 | 1.51633 / 64.2 | element 17 |
| 32 | -30.259 | 1.2 | 1.901355 / 31.6 | element 18 |
| 33 | -463.789 | d33 | air |  |
| 34 | -230.987 | 1.3 | 1.772499 / 49.6 | element 19 |
| 35 | 28.265 | 3.03 | air |  |
| 36 | 36.311 | 3.28 | 1.846658 / 23.9 | element 20 |
| 37 | 80.886 | d37 | air |  |
| 38 | infinity | d38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | 0 | -4.25847E-06 | -1.01614E-08 | -4.72845E-11 |
| 30 | 0 | 1.54192E-06 | -9.35298E-10 | -2.63002E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.01 | mm | 0.116 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 68.17 | mm | 0.273 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 293.8 | mm | 1.18 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints R30 = -344.991. It is read as -44.991, one digit too many: only then do the
  printed focal lengths follow and does the image stay in place.
- Surface 16 is an adjustable stop that cuts stray light.
- The table was read by an AI from the text of the patent and traced before it was taken.
