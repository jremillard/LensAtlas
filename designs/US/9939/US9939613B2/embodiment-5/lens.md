# Miniature camera lens, 5 elements, 2.594 mm, f/2.9

- lens: US9939613B2/embodiment-5
- source: US9939613B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.594
- f_number: 2.9
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent
"Single focal length lens system, camera, and automobile". It has 5 elements and 7 aspheric
surfaces. The focal length is 2.594 mm at f/2.9, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.7287 | 0.6 | 1.72916 / 54.7 | element 1 |
| 2 | 6.6309 | 2.3 | air |  |
| 3 | -229.6326 | 0.84 | 1.5346 / 56.3 | element 2, asphere |
| 4 | 2.6839 | 2.85 | air | asphere |
| 5 | 10.9309 | 3.09 | 1.6345 / 23.9 | element 3, asphere |
| 6 | -8.711 | 0.47 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.8161 | 2.4 | 1.82115 / 24.1 | element 4, asphere |
| 9 | 1.644 | 2.95 | 1.61881 / 63.9 | element 5, asphere |
| 10 | -4.1522 | 4.355 | air | asphere |
| 11 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1000 | 4.0763E-04 | -4.09635E-07 | -1.02624E-07 | -1.36542E-08 | -8.51123E-10 | -6.47434E-12 | -4.26061E-13 |
| 4 | -0.826237 | 2.25543E-05 | 2.23243E-04 | 5.83952E-06 | 3.73936E-06 | 9.83906E-09 | 0 | 0 |
| 5 | -33.8965 | 1.39142E-03 | 1.25248E-04 | -1.38836E-06 | 4.35285E-06 | 2.65445E-07 | 0 | 0 |
| 6 | 1.07958 | -8.10132E-04 | 9.49817E-04 | -3.72019E-05 | 3.00728E-06 | -5.9996E-07 | -7.14312E-07 | 3.29022E-07 |
| 8 | -0.622451 | -2.20975E-03 | -1.71634E-05 | 8.30452E-04 | -2.37223E-04 | -8.76248E-05 | 1.00417E-05 | 1.81446E-05 |
| 9 | -0.891638 | -8.12343E-03 | -5.92764E-04 | 8.23238E-04 | -1.63472E-04 | 9.70445E-06 | 6.349E-06 | -1.16995E-06 |
| 10 | -2.1198 | -6.16754E-04 | 4.65339E-04 | -5.80184E-05 | 3.77877E-06 | -2.44485E-07 | 5.3818E-07 | -9.4425E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5944 | mm | 0.0104 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 3.5924 | mm | 0.0718 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 1.84976). The patent means something else, or the number was misread.
