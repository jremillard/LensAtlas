# Telephoto lens, 3 elements, 4.48 mm, f/4

- lens: US7646553B2/example-1
- source: US7646553B2
- example: Example 1, in text.md
- type: telephoto lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: 4
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Opto, Inc. from the patent "Imaging optical system". It has 3
elements and 6 aspheric surfaces. The focal length is 4.48 mm at f/4, with a half field of 3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.1075 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.922 | 0.871 | 1.62971 / 50.3 | element 1, asphere |
| 2 | 6.04 | 0.215 | air | asphere |
| 3 | infinity | 0.881 | air | stop |
| 4 | -3.736 | 0.794 | 1.5834 / 30.23 | element 2, asphere |
| 5 | -2.547 | 0.346 | air | asphere |
| 6 | 4.21 | 0.6 | 1.53048 / 55.72 | element 3, asphere |
| 7 | 1.563 | 0.483 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.388976 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.64052971 | -2.5176297E-03 | 1.4873782E-02 | -1.3524321E-02 | 4.7745052E-03 |
| 2 | 1.4982203 | -1.318375E-02 | 8.1737234E-03 | -1.4045167E-02 | 1.9222229E-02 |
| 4 | 0.022842 | 4.5326867E-03 | -2.1564584E-01 | 1.7884819E-01 | -1.2781283E-01 |
| 5 | 0.2334613 | -1.2983852E-02 | -1.461719E-02 | -9.3859672E-03 | 6.7788275E-03 |
| 6 | -5 | -2.3227104E-01 | 5.7072422E-02 | 1.5872553E-04 | -9.276617E-04 |
| 7 | -7 | -1.0446996E-01 | 2.0883036E-02 | -2.5247656E-03 | 9.5140585E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
