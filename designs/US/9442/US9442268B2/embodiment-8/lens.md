# Miniature camera lens, 3 elements, 0.84 mm, f/2.17

- lens: US9442268B2/embodiment-8
- source: US9442268B2
- example: Embodiment 8, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.84
- f_number: 2.17
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Annular optical element and
optical photographing lens assembly". It has 3 elements and 6 aspheric surfaces. The focal length is
0.84 mm at f/2.17, with a half field of 37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.045 | air | stop |
| 2 | 0.432 | 0.244 | 1.544 / 55.9 | element 1, asphere |
| 3 | 100 | 0.101 | air | asphere |
| 4 | -0.318 | 0.15 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.391 | 0.096 | air | asphere |
| 6 | 0.456 | 0.197 | 1.544 / 55.9 | element 3, asphere |
| 7 | 0.375 | 0.1 | air | asphere |
| 8 | infinity | 0.15 | 1.517 / 64.2 |  |
| 9 | infinity | 0.126 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.4186 | 2.1017E+00 | 1.024E+03 | -1.1031E+05 | 6.2276E+06 | -1.9754E+08 | 3.2904E+09 | -2.2367E+10 |
| 3 | 90 | -9.568E+00 | 3.6213E+02 | -2.6607E+04 | 7.4027E+05 | -8.632E+06 | -4.283E+06 | 6.0169E+08 |
| 4 | -2.8644 | -3.1999E+01 | 1.0333E+03 | -5.9902E+04 | 2.1019E+06 | -3.2511E+07 | 1.5985E+08 | 3.8813E+08 |
| 5 | -0.17432 | -1.426E+01 | 9.2802E+01 | 1.3567E+04 | -5.5755E+05 | 1.1294E+07 | -1.0746E+08 | 3.8363E+08 |
| 6 | -8.8347 | -1.6128E+01 | 2.2278E+02 | -1.9468E+03 | 1.1809E+04 | -4.7107E+04 | 1.0883E+05 | -1.0856E+05 |
| 7 | -2.0752 | -1.4144E+01 | 1.4449E+02 | -1.0659E+03 | 5.2195E+03 | -1.5814E+04 | 2.6424E+04 | -1.8475E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.84 | mm | 0.006 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.8 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.24 | mm | 0.106 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -27.78 | mm | 0.222 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -27.1199): very weak element (printed -27.78, calc
  -27.12); rounded table values.
