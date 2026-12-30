# Miniature camera lens, 3 elements, 1.73 mm, f/2.58

- lens: US9007701B2/embodiment-4
- source: US9007701B2
- example: Embodiment 4, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.73
- f_number: 2.58
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
pickup". It has 3 elements and 6 aspheric surfaces. The focal length is 1.73 mm at f/2.58, with a
half field of 30.3 degrees.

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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.741225 | 0.25 | 1.634 / 23.8 | element 1, asphere |
| 2 | 0.430688 | 0.254 | air | asphere |
| 3 | infinity | -0.012 | air | stop |
| 4 | 1.543441 | 0.858 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.592594 | -0.018 | air | asphere |
| 6 | infinity | 0.062 | air |  |
| 7 | 1.14814 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 8 | 0.597352 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 |  |
| 10 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.50074E-01 | -7.9234E-01 | -5.66877E+00 | 3.42366E+01 | -6.03003E+01 | -6.88757E+00 | 0 |
| 2 | 0 | 1.66049E-01 | -1.3419E+01 | 1.04907E+02 | -4.39544E+02 | 2.97229E-05 | 0 | 0 |
| 4 | -1 | 2.72324E-02 | 2.37969E+00 | -2.27972E+01 | 8.23648E+01 | 2.95737E-05 | 0 | 0 |
| 5 | -1 | -4.44818E-01 | 2.6485E+00 | -1.56963E+01 | 3.63029E+01 | -2.57814E+01 | -7.60273E-01 | 0 |
| 7 | -17.9356 | -9.82562E-02 | -1.2704E+00 | 1.98691E+00 | 9.51324E+00 | -5.00195E+01 | -1.04396E+01 | 1.62333E+02 |
| 8 | -1 | -1.67723E+00 | 4.93515E+00 | -1.19649E+01 | 1.70356E+01 | -1.39618E+01 | 6.02624E+00 | 3.0288E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.73 | mm | 0.00692 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
