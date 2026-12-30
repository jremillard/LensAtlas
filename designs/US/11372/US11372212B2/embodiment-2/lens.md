# Camera lens, 6 elements, 4.098 mm, f/1.75

- lens: US11372212B2/embodiment-2
- source: US11372212B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.098
- f_number: 1.75
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including six
lenses of +-+-+- refractive powers". It has 6 elements and 2 aspheric surfaces. The focal length is
4.098 mm at f/1.75.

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
| 1 | 11.793 | 0.303 | 1.5467 / 55.82 | element 1 |
| 2 | -6.952 | 0.031 | air | asphere |
| 3 | 2.689 | 0.428 | 1.6781 / 19.39 | element 2, asphere |
| 4 | 2.025 | 0.231 | air |  |
| 5 | -390.879 | 0.604 | 1.5467 / 55.82 | element 3 |
| 6 | -3.6 | 0.617 | air |  |
| 7 | 4.001 | 0.256 | 1.6516 / 22.54 | element 4 |
| 8 | 2.635 | 0.276 | air |  |
| 9 | 7.39 | 0.826 | 1.5467 / 55.82 | element 5 |
| 10 | -2.683 | 0.583 | air |  |
| 11 | 3.207 | 0.426 | 1.5461 / 56.03 | element 6 |
| 12 | 1.104 | 0.637 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A12 | A14 | A16 |
|---|---|---|---|---|
| 2 | 0 | 6.75E-01 | 1.265E+00 | 0 |
| 3 | 0 | 9.95E-01 | 1.195E+00 | 1.245E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.098 | mm | 0.0164 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
