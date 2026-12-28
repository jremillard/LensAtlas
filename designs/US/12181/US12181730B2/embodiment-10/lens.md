# Telephoto lens, 6 elements, 14 mm, f/3.25

- lens: US12181730B2/embodiment-10
- source: US12181730B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 3.25
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 6 elements and 10 aspheric surfaces. The focal
length is 14 mm at f/3.25, with a half field of 9.7 degrees.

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
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.4644 | 6.672 | 1.544 / 56 | element 1 |
| 2 | 27.5634 | 1 | air |  |
| 3 | infinity | -0.342 | air | stop |
| 4 | 5.39 | 1.816 | 1.544 / 56 | element 2, asphere |
| 5 | -6.623 | 0.03 | air | asphere |
| 6 | 41.605 | 0.487 | 1.582 / 30.2 | element 3, asphere |
| 7 | 2.605 | 1.338 | air | asphere |
| 8 | -13.053 | 1.041 | 1.544 / 56 | element 4, asphere |
| 9 | -4.563 | 0.039 | air | asphere |
| 10 | 4.87 | 0.932 | 1.713 / 12.4 | element 5, asphere |
| 11 | 4.403 | 0.077 | air | asphere |
| 12 | 1.701 | 0.352 | 1.534 / 56 | element 6, asphere |
| 13 | 1.568 | 1.68 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 6.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.72098 | -1.4355E-03 | -1.7313E-04 | 2.4599E-05 | -5.2156E-06 | 0 | 0 | 0 |
| 5 | 0 | 8.7428E-03 | 1.0436E-03 | -1.0091E-03 | 2.351E-04 | -2.1242E-05 | 0 | 0 |
| 6 | 89.998 | -2.6645E-02 | 1.2664E-02 | -4.9677E-03 | 1.2035E-03 | -1.4942E-04 | 6.7554E-06 | 0 |
| 7 | -0.3278 | -3.373E-02 | 1.1728E-02 | -5.9637E-03 | 1.7407E-03 | -2.5602E-04 | 1.4627E-05 | 0 |
| 8 | 0 | 4.1558E-02 | -1.0725E-02 | 1.7979E-03 | -3.682E-04 | 7.0781E-05 | -6.0305E-06 | 0 |
| 9 | 1.5061 | 3.5263E-02 | -9.4949E-03 | 1.9847E-03 | -4.0588E-04 | 6.7709E-05 | -5.0931E-06 | 0 |
| 10 | 2.6731 | -5.2103E-03 | 8.229E-04 | -2.7359E-04 | 1.0295E-04 | -6.2885E-05 | 1.5212E-05 | -1.2778E-06 |
| 11 | 2.865 | -1.3567E-02 | 6.1233E-03 | -2.8464E-03 | 1.0716E-03 | -4.3041E-04 | 1.0283E-04 | -9.7691E-06 |
| 12 | -0.46809 | -3.8449E-02 | -9.8801E-03 | 9.1948E-04 | -2.1259E-04 | 1.7167E-04 | -3.439E-05 | 1.0682E-06 |
| 13 | -1.5438 | -1.993E-02 | -5.9077E-03 | -1.4495E-03 | 1.6468E-03 | -3.7665E-04 | 2.8089E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 567.98 | mm | 4.54 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.79 | mm | 0.0383 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.36 | mm | 0.0989 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -380.51 | mm | 3.04 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -478.96 | mm | 3.83 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
