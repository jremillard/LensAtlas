# Camera lens, 8 elements, 1.101 mm, f/4.25

- lens: US11460676B2/example-2
- source: US11460676B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.101
- f_number: 4.25
- half_field_deg: 40.25
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system and endoscope". It
has 8 elements and one aspheric surface. The focal length is 1.101 mm at f/4.25, with a half field
of 40.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88815 / 40.76 | element 1 |
| 2 | 1.4893 | 0.53 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.12 |  |
| 4 | infinity | 0.1992 | air |  |
| 5 | -3.375 | 0.32 | 1.88815 / 40.76 | element 2 |
| 6 | 1.4969 | 0.8016 | 1.85504 / 23.78 | element 3 |
| 7 | -9.6452 | 0.27139 | air |  |
| 8 | 1.6129 | 0.5058 | 1.48915 / 70.23 | element 4 |
| 9 | 1.8991 | 1.68431 | air |  |
| 10 | infinity | 0.0192 | air | stop |
| 11 | 2.8602 | 0.45 | 1.65141 / 53.02 | element 5 |
| 12 | -1.455 | 0.3 | 1.82017 / 46.62 | element 6 |
| 13 | -9.634 | 1.1665 | air |  |
| 14 | 686.1721 | 0.9 | 1.68084 / 54.89 | element 7, asphere |
| 15 | -1.3926 | 0.35 | 1.85504 / 23.78 | element 8 |
| 16 | -2.3789 | 0.2646 | air |  |
| 17 | infinity | 0.2 | 1.54617 / 69.87 |  |
| 18 | infinity | 0.16 | 1.3786 / 106.18 |  |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 5.541 | 1.64129 / 55.38 |  |
| 21 | infinity | 0.3179 | 1.507 / 63.26 |  |
| 22 | infinity | -0.063156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 363.9601 | -1.7143E-02 | -2.7983E-04 | 6.2807E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.101 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.25 deg | 1.141 | mm | 0.0228 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.723313). The patent means something else, or the number was misread.
