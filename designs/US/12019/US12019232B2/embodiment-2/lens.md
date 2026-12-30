# Endoscope objective, 2 elements, 0.586 mm, f/2.822

- lens: US12019232B2/embodiment-2
- source: US12019232B2
- example: Embodiment 2 (Table 2-1), in text.md
- type: endoscope objective
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.586
- f_number: 2.822
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by JIANGXI LIANCHUANG ELECTRONIC CO., LTD. from the patent "Endoscope lens,
camera module and endoscope". It has 2 elements and 4 aspheric surfaces. The focal length is 0.586
mm at f/2.822, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10.047714 from surface 1.
- Stop: 0.047714 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.976923 | 0.496712 | 1.851 / 40.1 | element 1, asphere |
| 2 | -0.380989 | 0.019344 | air | asphere |
| 3 | 3.204712 | 0.299125 | 1.545 / 56 | element 2, asphere |
| 4 | 0.646387 | 0.15 | air | asphere |
| 5 | infinity | 0.21 | 1.517 / 64.21 |  |
| 6 | infinity | 0.098817 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 27.759809 | -0.4360434 | -483.5128 | 1.220048E+04 | 3.278592E+05 | -1.054969E+07 |
| 2 | -2.351084 | -3.402961 | -41.21543 | 627.0839 | -5692.451 | 2.306126E+04 |
| 3 | 45.06224 | -1.409672 | -56.34296 | 127.878 | 1645.103 | -5311.689 |
| 4 | 0.449844 | -2.344056 | -32.54907 | 153.5844 | -338.6175 | 206.071 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.586 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
