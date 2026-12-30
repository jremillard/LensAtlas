# Wide-angle lens, 10 elements, 100 mm, f/2.8

- lens: US5477388A/embodiment-13
- source: US5477388A
- example: Embodiment 13, in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has
10 elements and one aspheric surface. The focal length is 100 mm at f/2.8, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.98 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 453.027 | 9.783 | 1.63246 / 63.8 | element 1 |
| 2 | 59.783 | 46.196 | air | asphere |
| 3 | 351.331 | 54.348 | 1.80411 / 46.5 | element 2 |
| 4 | 68.542 | 43.478 | 1.59507 / 35.5 | element 3 |
| 5 | -1142.44 | 0.543 | air |  |
| 6 | 137.125 | 65.217 | 1.60717 / 40.3 | element 4 |
| 7 | infinity | 11.96 | air |  |
| 8 | -434.445 | 21.739 | 1.58913 / 61.1 | element 5 |
| 9 | -55.435 | 8.152 | 1.80218 / 44.7 | element 6 |
| 10 | -107.065 | 13.315 | air |  |
| 11 | 763.587 | 22.283 | 1.54739 / 53.5 | element 7 |
| 12 | -114.098 | 6.522 | 1.80384 / 33.9 | element 8 |
| 13 | 258.109 | 9.783 | air |  |
| 14 | -282.179 | 16.304 | 1.62041 / 60.1 | element 9 |
| 15 | -100.419 | 0.543 | air |  |
| 16 | 2717.39 | 15.217 | 1.62041 / 60.1 | element 10 |
| 17 | -203.516 | 205.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 2 | -1 | 1.5574E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
