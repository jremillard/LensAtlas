# Miniature camera lens, 6 elements, 1 mm, f/2

- lens: US8830591B2/example-1
- source: US8830591B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 6 elements and 7 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 116.582 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.5658 | 0.2043 | 1.53389 / 56 | element 1, asphere |
| 2 | 141.2691 | 0.076 | air | asphere |
| 3 | 0.6591 | 0.4462 | 1.63351 / 23.6 | element 2, asphere |
| 4 | 3.8348 | 0.2004 | air | asphere |
| 5 | -0.5581 | 0.2327 | 1.80518 / 25.4 | element 3 |
| 6 | 1.3129 | 0.352 | 1.7725 / 49.6 | element 4 |
| 7 | -1.3129 | 0.0338 | air |  |
| 8 | 1.6504 | 0.4158 | 1.53389 / 56 | element 5, asphere |
| 9 | -0.9442 | 1.576 | air | asphere |
| 10 | 1.4487 | 0.3906 | 1.53389 / 56 | element 6, asphere |
| 11 | infinity | 0.0391 | air |  |
| 12 | infinity | 0.1367 | 1.52 / 63.4 |  |
| 13 | infinity | 0.009148 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.2585 | -8.4103E-02 | 4.4508E+00 | -9.023E+00 | -2.2678E+00 | 1.9176E+01 | 1.4409E+01 | -8.3711E+01 |
| 2 | -2971901 | 1.9432E-02 | 1.1776E+01 | -2.6878E+01 | 6.4573E+00 | 6.3919E+00 | 1.2918E+02 | -2.0234E+02 |
| 3 | -0.14278 | 4.9644E-02 | 2.4117E+00 | -1.3709E+01 | 2.2952E+01 | -1.3297E+00 | -2.334E+01 | 3.7625E+01 |
| 4 | 60.392 | -2.5992E-02 | -1.5504E+00 | 2.0516E+01 | -1.3218E+02 | 2.7205E+02 | 9.0129E+02 | -6.1043E+03 |
| 8 | -0.922904 | -4.4217E-02 | -1.9789E-01 | 2.5528E+00 | -1.2476E+01 | 2.2419E+01 | 1.114E+01 | -7.523E+01 |
| 9 | 0.6531 | -4.5023E-02 | 3.1598E-01 | 1.3435E+00 | -6.2372E+00 | 1.1296E+01 | 3.7351E+00 | -2.6006E+01 |
| 10 | -0.6757 | 0 | -9.8182E-02 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | 7.5968E+01 | -1.6197E+01 | 7.8426E+00 | -6.0387E+00 | 3.1729E+00 | -8.379E+00 | 2.6881E+01 |
| 2 | 3.2403E+02 | -1.2725E+03 | 1.1206E+03 | 4.7628E+02 | 5.0582E+02 | -5.1252E+02 | 1.6064E+03 |
| 3 | -1.4707E+02 | 5.7815E+02 | -8.6424E+02 | 1.3059E+01 | 1.6162E+03 | 1.9553E+03 | -2.2849E+04 |
| 4 | 1.5729E+04 | -2.425E+04 | 1.0726E+04 | 2.3339E+04 | 1.7973E+04 | -1.2236E+05 | 4.1386E+05 |
| 8 | 2.9712E+01 | 1.1328E+02 | -9.4279E+01 | -3.1389E+00 | -1.0521E+01 | -2.4805E+01 | -1.9824E+01 |
| 9 | -1.7964E+01 | 1.1789E+02 | -9.2284E+01 | -9.5165E+00 | 1.6864E+01 | -1.8239E+00 | 4.7057E+00 |
| 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -7.289E+01 | -2.8283E+00 | -8.8073E+01 | 2.3903E+02 |
| 2 | -2.1433E+03 | -1.5164E+02 | -1.5495E+04 | 1.1725E+04 |
| 3 | 2.0585E+04 | 3.4765E+04 | 7.3863E+04 | -1.8784E+05 |
| 4 | -1.7781E+05 | -4.579E+05 | -4.0496E+06 | 6.2426E+06 |
| 8 | 1.825E+02 | 2.7805E+02 | 1.2789E+02 | -1.3434E+03 |
| 9 | 5.0412E+01 | 4.7616E+01 | -1.5401E+02 | 1.2313E+02 |
| 10 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 0.538 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
