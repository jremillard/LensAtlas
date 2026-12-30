# Wide-angle lens, 6 elements, 1.75 mm, f/2.28

- lens: US10890737B2/example-4
- source: US10890737B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.75
- f_number: 2.28
- half_field_deg: 63.26
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.75 mm at f/2.28, with a half field
of 63.26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3155 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.672 | 0.357 | 1.667 / 20.35 | element 1, asphere |
| 2 | 1.301 | 0.631 | air | asphere |
| 3 | 11.175 | 0.609 | 1.546 / 56.11 | element 2, asphere |
| 4 | -1.382 | 0.117 | air | asphere |
| 5 | 2.906 | 0.18 | 1.667 / 20.35 | element 3, asphere |
| 6 | 1.728 | 0.021 | air | asphere |
| 7 | 1.688 | 0.18 | 1.667 / 20.35 | element 4, asphere |
| 8 | 1.943 | 0.109 | air | asphere |
| 9 | -16.635 | 0.858 | 1.546 / 56.11 | element 5, asphere |
| 10 | -0.714 | 0.031 | air | asphere |
| 11 | 1.31 | 0.352 | 1.667 / 20.35 | element 6, asphere |
| 12 | 0.546 | 0.359 | air | asphere |
| 13 | infinity | 0.11 | 1.518 / 64.2 |  |
| 14 | infinity | 0.622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.84991E-01 | -7.14219E-02 | 1.59948E-02 | 7.44179E-02 | -6.44078E-02 | 1.23278E-02 | 0 |
| 2 | 0 | 3.996E-01 | -1.17734E-01 | 1.98169E+00 | -8.01555E+00 | 1.93366E+01 | -1.64648E+01 | 0 |
| 3 | -96.8 | -1.9839E-01 | -4.48524E-01 | -9.07313E-01 | 9.24328E+00 | -6.89974E+01 | 1.40373E+02 | 0 |
| 4 | 1.919 | -6.21149E-01 | 1.83481E+00 | -4.11768E+00 | 3.58827E+00 | 1.91445E+00 | -4.94146E+00 | 0 |
| 5 | 0 | -8.31476E-01 | 2.07619E+00 | -4.27107E+00 | 5.47547E+00 | -3.56871E+00 | 9.26189E-01 | 0 |
| 6 | -1.563 | -4.00129E-01 | 7.79868E-01 | -1.18467E+00 | 1.15699E+00 | -6.65897E-01 | 1.63749E-01 | 0 |
| 7 | -1.55 | -3.32871E-01 | 3.97841E-01 | -4.37877E-01 | 4.8033E-01 | -3.83702E-01 | 1.21861E-01 | 0 |
| 8 | -1.562 | -3.00262E-01 | 3.62156E-01 | -4.05155E-01 | 3.94444E-01 | -2.79985E-01 | 8.37939E-02 | 0 |
| 9 | 99 | 1.74445E-01 | -3.55849E-01 | 8.2003E-01 | -1.01542E+00 | 6.44041E-01 | -1.64629E-01 | 0 |
| 10 | -0.7694 | 6.45178E-01 | -1.22654E+00 | 2.06539E+00 | -2.18676E+00 | 1.35461E+00 | -3.38201E-01 | 0 |
| 11 | 0 | -8.10587E-01 | 8.48686E-01 | -1.52516E+00 | 2.0582E+00 | -1.72099E+00 | 7.71724E-01 | -1.42939E-01 |
| 12 | -3.64 | -2.8965E-01 | 2.13412E-01 | -1.14006E-01 | 3.75651E-02 | -7.38112E-03 | 7.66181E-04 | -3.19817E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.75 | mm | 0.017 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 1.759 mm and the patent prints 1.75. The cause is not known; real
  rays focus sharply at the printed image plane. The tolerance of the expected value is wide enough
  for this.
- The stop was added in the second check from the text of the patent. The text says only that the
  stop lies between the first and the second lens.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 11 and 12 were missing or had been read wrongly.
