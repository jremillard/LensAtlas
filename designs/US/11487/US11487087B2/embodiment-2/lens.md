# Camera lens, 8 elements, 4.29 mm, f/1.48

- lens: US11487087B2/embodiment-2
- source: US11487087B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.29
- f_number: 1.48
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It has 8
elements and 3 aspheric surfaces. The focal length is 4.29 mm at f/1.48.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.818 | 0.466 | 1.545 / 55.81 | element 1 |
| 2 | 3.777 | 0.047 | air | asphere |
| 3 | 2.116 | 0.261 | 1.6701 / 19.39 | element 2, asphere |
| 4 | 2.004 | 0.274 | air | asphere |
| 5 | 3.316 | 0.28 | 1.6359 / 23.82 | element 3 |
| 6 | 2.374 | 0.051 | air |  |
| 7 | 2.817 | 0.586 | 1.545 / 55.81 | element 4 |
| 8 | 12.776 | 0.202 | air |  |
| 9 | 4.214 | 0.289 | 1.545 / 55.81 | element 5 |
| 10 | 5.693 | 0.5 | air |  |
| 11 | 6.246 | 0.344 | 1.6359 / 23.82 | element 6 |
| 12 | 2.68 | 0.084 | air |  |
| 13 | 1.709 | 0.569 | 1.545 / 55.81 | element 7 |
| 14 | -28.333 | 0.801 | air |  |
| 15 | -15.992 | 0.288 | 1.5346 / 55.69 | element 8 |
| 16 | 2.915 | 0.311 | air |  |
| 17 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 18 | infinity | 0.373 | air | to the image |

Materials are index / Abbe number.

| surface | K | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|
| 2 | 0 | 1.135E+00 | 1.295E+00 | 0 | 0 |
| 3 | 0 | 1.75E-01 | 1.195E+00 | 2.575E+00 | 0 |
| 4 | 0 | 4.55E-01 | 1.265E+00 | 1.545E+00 | 1.675E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.29 | mm | 0.0172 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
