# Zoom lens, 14 elements, 9.021 to 53.5 mm, f/2

- lens: US5719708A/embodiment-4
- source: US5719708A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.021 to 53.5
- f_number: 2
- half_field_deg: 25.81 to 4.16
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements and
2 aspheric surfaces. The focal length is 9.021 to 53.5 mm at f/2, with a half field of 25.81 to 4.16
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.021 | 2 | 25.81 | 1.5 | 24.1218 | 8.0314 | 9.160044 |
| 2 | 22.133 | 2 | 10.21 | 13.9496 | 11.6573 | 5.487 | 11.768066 |
| 3 | 53.503 | 2 | 4.16 | 23.5866 | 2.0011 | 7.3615 | 10.17073 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.3846 | 1.8 | 1.84281 / 21 | element 1 |
| 2 | 35.2212 | 5.3 | 1.6052 / 65.48 | element 2 |
| 3 | -331.6776 | 0.1 | air |  |
| 4 | 29.6916 | 3.8008 | 1.43985 / 94.979 | element 3 |
| 5 | 76.5519 | d5 | air |  |
| 6 | 77.7855 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 12.7997 | 3.8497 | air |  |
| 8 | -39.1256 | 1 | 1.62032 / 63.39 | element 5 |
| 9 | 58.6801 | 0.2 | air |  |
| 10 | 16.3054 | 2.2005 | 1.84281 / 21 | element 6 |
| 11 | 45.4293 | 1.4 | air |  |
| 12 | -22.4548 | 1.0092 | 1.62032 / 63.39 | element 7 |
| 13 | 30.1883 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 14.3177 | 2 | 1.62032 / 63.39 | element 8, asphere |
| 16 | 180.6061 | 0.1 | air |  |
| 17 | 11.6767 | 2.5656 | 1.64254 / 60.09 | element 9 |
| 18 | -53.0273 | 0.9 | 1.63004 / 35.7 | element 10 |
| 19 | 9.1445 | d19 | air |  |
| 20 | 22.8697 | 2.4398 | 1.69979 / 55.53 | element 11, asphere |
| 21 | -39.9919 | 0.8017 | 1.67158 / 33.04 | element 12 |
| 22 | 30.5 | 0.1 | air |  |
| 23 | 13.4165 | 3.0355 | 1.65425 / 58.52 | element 13 |
| 24 | -27.6806 | 0.1 | air |  |
| 25 | 17.899 | 1.5019 | 1.63004 / 35.7 | element 14 |
| 26 | 8.28 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -4.3008E-05 | -8.4119E-08 | 3.6356E-10 | 1.0691E-11 |
| 20 | 0 | -1.3801E-04 | -5.2879E-07 | -1.2905E-09 | -1.045E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.021 | mm | 0.0361 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.133 | mm | 0.0885 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 53.503 | mm | 0.42 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints a last space D3' for each position, for an object at a finite distance. The
  spaces here are for an object at infinity.
- The calculated focal lengths (`f_2`, `f_3`) are 0.3 to 0.7 % shorter than printed, and the image
  moves by 0.3 mm. With a radius of 78.55 instead of 76.55 at surface 5, or -311.68 instead of
  -331.68 at surface 3, all three agree within 0.02 %. So one digit of the first lens group is
  misprinted, and the table is kept as printed.
- The text of the patent prints the exponent of A8 at surface 15 without its minus sign, a fault of
  the text. It is read as negative.
