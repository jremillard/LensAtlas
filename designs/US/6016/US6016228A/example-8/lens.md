# Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 3.983

- lens: US6016228A/example-8
- source: US6016228A
- example: Example 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8 to 3.983
- half_field_deg: 33.059 to 11.236
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 7 elements and 1
aspheric surface. The focal length is 9 to 27 mm at f/2.8 to 3.983, with a half field of 33.059 to
11.236 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d9 | d13 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 33.059 | 1 | 21.89 | 15.023 | 4.179 | 2 | 1.289802 |
| 2 | 15.59 | 3.374 | 19.21 | 10.882 | 12.007 | 7.392 | 9.875 | 3.936 | 1.28958 |
| 3 | 27 | 3.983 | 11.236 | 19.89 | 3 | 1.5 | 12.5 | 7.202 | 1.289604 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.4069 | 5.7 | 1.51633 / 64.14 | element 1 |
| 2 | infinity | d2 | air |  |
| 3 | 79.0345 | 1.3923 | 1.51633 / 64.14 | element 2 |
| 4 | 14.8002 | 4.6342 | air |  |
| 5 | -1666.9155 | 1.365 | 1.51633 / 64.14 | element 3 |
| 6 | 13.5757 | 5.9493 | air |  |
| 7 | 15.749 | 2.5019 | 1.84666 / 23.78 | element 4 |
| 8 | 20.2359 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 29.5959 | 5.0728 | 1.72916 / 54.68 | element 5 |
| 11 | -18.7064 | 0.1647 | air |  |
| 12 | -16.5207 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | -72.5622 | d13 | air |  |
| 14 | 104.1454 | 3.3133 | 1.56384 / 60.67 | element 7, asphere |
| 15 | -17.9843 | d15 | air |  |
| 16 | infinity | 21 | 1.51633 / 64.14 | filter or cover plate |
| 17 | infinity | 1 | air |  |
| 18 | infinity | 1 | 1.51 / 75 | filter or cover plate |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 0.8 | 1.523 / 55 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -5.7408E-05 | 8.5612E-08 | -1.6458E-09 | 1.4584E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
