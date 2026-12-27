# Camera lens, 8 elements, 1.107 mm, f/4.19

- lens: US11460676B2/example-1
- source: US11460676B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.107
- f_number: 4.19
- half_field_deg: 39.8
- wavelength_um: 0.5461
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Objective optical system and endoscope". It
has 8 elements and one aspheric surface. The focal length is 1.107 mm at f/4.19, with a half field
of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88815 / 40.76 | element 1 |
| 2 | 1.6173 | 0.6234 | air |  |
| 3 | infinity | 0.3 | 1.523 / 65.12 |  |
| 4 | infinity | 0.2296 | air |  |
| 5 | -3.8077 | 0.32 | 1.88815 / 40.76 | element 2 |
| 6 | 1.6097 | 0.871 | 1.85504 / 23.78 | element 3 |
| 7 | -8.9002 | 0.3459 | air |  |
| 8 | 1.6874 | 0.5682 | 1.48915 / 70.23 | element 4 |
| 9 | 2.0105 | 1.81407 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | 3.551 | 0.45 | 1.68084 / 54.89 | element 5 |
| 12 | -1.3567 | 0.3 | 1.82017 / 46.62 | element 6 |
| 13 | -12.9458 | 1.2362 | air |  |
| 14 | 92.317 | 0.9 | 1.68084 / 54.89 | element 7, asphere |
| 15 | -1.4523 | 0.35 | 1.85504 / 23.78 | element 8 |
| 16 | -2.3536 | 0.2964 | air |  |
| 17 | infinity | 0.2 | 1.54617 / 69.87 |  |
| 18 | infinity | 0.16 | 1.3786 / 106.18 |  |
| 19 | infinity | 0.22 | air |  |
| 20 | infinity | 5.541 | 1.64129 / 55.38 |  |
| 21 | infinity | 0.3199 | 1.507 / 63.26 |  |
| 22 | infinity | -0.063762 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -34.9348 | -1.6411E-02 | 1.8958E-03 | -5.5499E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.107 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.8 deg | 1.141 | mm | 0.0228 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih`
  (calculated 0.719624). The patent means something else, or the number was misread.
