# Telephoto lens, 4 elements, 4.65 mm, f/2.8

- lens: US7061694B2/lens-table-1
- source: US7061694B2
- example: Lens table 1, in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.8
- half_field_deg: 33
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Image forming optical system and electronic
instrument using the same". It has 4 elements and 4 aspheric surfaces. The focal length is 4.65 mm
at f/2.8, with a half field of 33 degrees.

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
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.68 | 0.9 | 1.5163 / 64.1 | element 1 |
| 3 | -21.36 | 0.77 | air |  |
| 4 | -1.96 | 0.5 | 1.5839 / 30.2 | element 2, asphere |
| 5 | -30.6 | 1.47 | 1.5091 / 56.2 | element 3 |
| 6 | -1.18 | 0.05 | air | asphere |
| 7 | 2.21 | 0.65 | 1.5839 / 30.2 | element 4, asphere |
| 8 | 1.03 | 1.16 | air | asphere |
| 9 | infinity | 1 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -6.2276 | -7.2439E-02 | 3.0016E-02 | -3.716E-03 | -1.449E-04 |
| 6 | -3.8561 | -5.6955E-02 | 2.3202E-02 | -3.6193E-03 | 3.8559E-04 |
| 7 | -8.5014 | -3.7239E-03 | 0 | 0 | 0 |
| 8 | -5.0721 | -1.3207E-02 | 4.3425E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
