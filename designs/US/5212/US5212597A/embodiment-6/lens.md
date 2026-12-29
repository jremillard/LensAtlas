# Projection lens, 8 elements, 139.7 mm, f/1.1

- lens: US5212597A/embodiment-6
- source: US5212597A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 139.7
- f_number: 1.1
- half_field_deg: not given
- magnification: -0.04395604395604396
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens system for
projectors". It has 8 elements and 8 aspheric surfaces. The focal length is 139.7 mm at f/1.1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 3346.75 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 291.09 | 9 | 1.49217 / 57.2 | element 1, asphere |
| 2 | -1365.28 | 26.75 | air | asphere |
| 3 | -103.205 | 8 | 1.49217 / 57.2 | element 2, asphere |
| 4 | -116.777 | 11.02 | air | asphere |
| 5 | infinity | 4.5 | 1.62408 / 36.3 | element 3 |
| 6 | 121.018 | 4.14 | air |  |
| 7 | 124.755 | 23.5 | 1.59143 / 61.2 | element 4 |
| 8 | -828.36 | 22.59 | air |  |
| 9 | 100.283 | 35 | 1.59143 / 61.2 | element 5 |
| 10 | -165.552 | 4.75 | 1.81264 / 25.5 | element 6 |
| 11 | -374.431 | 40.06 | air |  |
| 12 | -288.57 | 7 | 1.49217 / 57.2 | element 7, asphere |
| 13 | -177.495 | 33.27 | air | asphere |
| 14 | -60.354 | 4.9 | 1.49217 / 57.2 | element 8, asphere |
| 15 | 1676.65 | 5.4 | air | asphere |
| 16 | infinity | 6.5 | 1.54212 |  |
| 17 | infinity | 4.81 | 1.43 |  |
| 18 | infinity | 5.75 | 1.57125 |  |
| 19 | infinity | 0.144713 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.7467192E-07 | -2.9699068E-12 | -4.0089825E-16 | -2.7906859E-19 |
| 2 | 0 | 1.5816232E-08 | 9.0793432E-12 | -5.2194187E-16 | -1.7256041E-19 |
| 3 | 0 | 7.0623531E-07 | -9.4976831E-11 | 8.7031708E-15 | -2.2250881E-19 |
| 4 | 0 | 4.6334921E-07 | -8.9595514E-11 | 8.1403418E-15 | -3.6618399E-19 |
| 12 | 0 | -7.9842886E-07 | 3.2004929E-11 | -1.6768159E-15 | -1.1752111E-20 |
| 13 | 0 | -4.0981541E-07 | -1.2683858E-11 | 3.6476696E-14 | -1.145902E-17 |
| 14 | 0 | 1.9494254E-07 | -1.7830976E-10 | 9.2302098E-14 | -1.9743393E-17 |
| 15 | 0 | 1.2820691E-08 | -4.9161488E-11 | 5.5677252E-15 | 4.8079855E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 139.7 | mm | 0.559 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints a projection magnification of 22.75; the light runs here from the screen to the
  picture tube, so it is, -0.04395604395604396, and no object distance. The object distance was
  calculated from it.
