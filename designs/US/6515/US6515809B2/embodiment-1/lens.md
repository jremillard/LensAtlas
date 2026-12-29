# Camera lens, 3 elements, 4.1 mm, f/5.6

- lens: US6515809B2/embodiment-1
- source: US6515809B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Fixed focal length lens system". It has 3
elements and 2 aspheric surfaces. The focal length is 4.1 mm at f/5.6.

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
| 1 | infinity | 0.35 | air | stop |
| 2 | 2.544 | 0.788 | 1.584 / 31 | element 1, asphere |
| 3 | 1.501 | 0.631 | air | asphere |
| 4 | -11.885 | 0.5 | 1.80518 / 25.43 | element 2 |
| 5 | 5 | 1.25 | 1.7545 / 51.57 | element 3 |
| 6 | -1.988 | 4.690159 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.6712E-02 | -7.6519E-02 | -1.1569E-05 | -1.542E-09 |
| 3 | 0 | 1.1568E-02 | -1.9311E-02 | 3.0223E-05 | 1.0039E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
