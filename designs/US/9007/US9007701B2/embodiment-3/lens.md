# Miniature camera lens, 3 elements, 1.66 mm, f/2.46

- lens: US9007701B2/embodiment-3
- source: US9007701B2
- example: Embodiment 3, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.66
- f_number: 2.46
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
pickup". It has 3 elements and 6 aspheric surfaces. The focal length is 1.66 mm at f/2.46, with a
half field of 31.4 degrees.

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
- Half field: 31.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.70125 | 0.25 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.43196 | 0.243 | air | asphere |
| 3 | infinity | 0.002 | air | stop |
| 4 | 2.01121 | 0.927 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.58908 | -0.115 | air | asphere |
| 6 | infinity | 0.155 | air |  |
| 7 | 1.06303 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 8 | 0.59744 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -8.42228E-02 | -2.62728E-01 | -4.72747E+00 | 1.87816E+01 | -3.16355E+01 | -6.88757E+00 | 0 |
| 2 | 0 | 7.00402E-02 | -3.45663E+00 | 1.85837E+01 | -1.73359E+02 | 2.91267E-05 | 0 | 0 |
| 4 | -1 | 2.60715E-02 | 7.00224E-01 | -1.90459E+01 | 9.56824E+01 | 2.91238E-05 | 0 | 0 |
| 5 | -1 | -5.07009E-01 | 2.84436E+00 | -1.54971E+01 | 3.28485E+01 | -2.57895E+01 | -7.60273E-01 | 0 |
| 7 | -16.6531 | 6.91948E-02 | -1.63434E+00 | 1.91143E+00 | 1.17809E+01 | -5.00173E+01 | -1.04396E+01 | 1.62333E+02 |
| 8 | -1 | -1.6273E+00 | 4.74313E+00 | -1.193E+01 | 1.75139E+01 | -1.39605E+01 | 6.03024E+00 | 3.0288E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.66 | mm | 0.00664 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
