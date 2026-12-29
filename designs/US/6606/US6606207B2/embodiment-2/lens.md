# Reproduction lens, 6 elements, 39.62 mm, f/5

- lens: US6606207B2/embodiment-2
- source: US6606207B2
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 39.62
- f_number: 5
- half_field_deg: not given
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Image reading lens and image reading
apparatus using the same". It has 6 elements and one aspheric surface. The focal length is 39.62 mm
at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 253.991 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.424 | 5.07 | 1.6968 / 55.5 | element 1 |
| 2 | 27.592 | 0.57 | air |  |
| 3 | -31.72 | 1.79 | 1.76182 / 26.5 | element 2 |
| 4 | 158.255 | 0.64 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 26.171 | 6.03 | 1.7725 / 49.6 | element 3 |
| 7 | -20.554 | 0.54 | air |  |
| 8 | -11.801 | 3.47 | 1.74077 / 27.8 | element 4 |
| 9 | -12.93 | 5.58 | air |  |
| 10 | -11.355 | 2.39 | 1.62588 / 35.7 | element 5 |
| 11 | -18.7 | 1.17 | air |  |
| 12 | -11.86 | 1.82 | 1.62588 / 35.7 | element 6, asphere |
| 13 | -19.709 | 2.3 | air |  |
| 14 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 15 | infinity | 1.3 | air |  |
| 16 | infinity | 0.7 | 1.51633 / 64.1 |  |
| 17 | infinity | 19.714557 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.0139997 | -8.93844E-06 | 9.02373E-08 | -3.17409E-09 | 2.2644E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.62 | mm | 0.158 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification, -0.189, and no object distance. The object distance was
  calculated from it.
