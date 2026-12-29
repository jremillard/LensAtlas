# Miniature camera lens, 3 elements, 4.1 mm, f/2.8

- lens: US5999334A/embodiment-3
- source: US5999334A
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Minolta Co., Ltd. from the patent "Fixed focal length lens system". It
has 3 elements and 3 aspheric surfaces. The focal length is 4.1 mm at f/2.8.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6 | air | stop |
| 2 | 3.453 | 0.8 | 1.584 / 31 | element 1, asphere |
| 3 | 2.144 | 0.8 | air | asphere |
| 4 | -9.81 | 0.5 | 1.7985 / 22.6 | element 2 |
| 5 | 5.714 | 1.65 | 1.7545 / 51.57 | element 3 |
| 6 | -2.165 | 4.840481 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.7624E-02 | -2.5787E-02 | 6.3226E-05 | 6.201E-09 |
| 3 | 0 | 7.502E-02 | -1.2569E-02 | 8.3697E-07 | -1.3242E-09 |
| 6 | 0 | 3.599E-03 | 2.7125E-05 | 1.5448E-04 | -1.4399E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
