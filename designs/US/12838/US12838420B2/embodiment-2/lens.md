# Wide-angle lens, 3 elements, 0.43 mm, f/3.3

- lens: US12838420B2/embodiment-2
- source: US12838420B2
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.43
- f_number: 3.3
- half_field_deg: 70.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal
length is 0.43 mm at f/3.3, with a half field of 70.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9615 | 0.13 | 1.544 / 56 | element 1, asphere |
| 2 | 0.2471 | 0.42 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 0.438 | 0.411 | 1.544 / 56 | element 2, asphere |
| 5 | -0.2064 | 0.04 | air | asphere |
| 6 | -0.5259 | 0.332 | 1.697 / 16.3 | element 3, asphere |
| 7 | 0.965 | 0.11 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.1431 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -7.57514 | 9.2637E-01 | -1.1248E+01 | 2.8992E+01 | -2.171E+01 |  |  |
| 2 | -0.791975 | 6.7611E+00 | -7.9528E+01 | 2.3547E+03 | -3.8197E+04 | 2.0665E+05 |  |
| 4 | -0.100458 | -3.6731E+00 | 4.109E+01 | -8.7215E+02 | 1.2845E+04 | -6.3390E+04 |  |
| 5 | -0.814275 | 3.8417E+01 | -9.112E+02 | 1.5727E+04 | -1.6655E+05 | 9.5218E+05 | -1.9443E+06 |
| 6 | -1.96399 | 3.0066E+01 | -9.7775E+02 | 1.8022E+04 | -2.1651E+05 | 1.3943E+06 | -3.5356E+06 |
| 7 | 5.15868 | 1.49E+00 | -3.0504E+01 | 1.5653E+02 | -2.4093E+02 |  |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.43 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
