# Miniature camera lens, 5 elements, 4.95 mm, f/2.89

- lens: US8659838B2/example-5
- source: US8659838B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.89
- half_field_deg: 35.453
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup device provided with image pickup lens, and mobile terminal provided with image pickup
device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.95 mm at f/2.89, with a
half field of 35.453 degrees.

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
- Half field: 35.453 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.666 | 0.82 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -18.998 | 0.02 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | 30.109 | 0.27 | 1.632 / 23.41 | element 2, asphere |
| 5 | 2.917 | 0.533 | air | asphere |
| 6 | -4.011 | 0.483 | 1.632 / 23.41 | element 3, asphere |
| 7 | -3.572 | 0.45 | air | asphere |
| 8 | -4.535 | 0.819 | 1.5447 / 56.15 | element 4, asphere |
| 9 | -1.823 | 0.744 | air | asphere |
| 10 | -1.697 | 0.45 | 1.62971 / 50.3 | element 5, asphere |
| 11 | 519.551 | 0.327 | air | asphere |
| 12 | infinity | 0.411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.0090835 | -5.3029E-03 | 6.1939E-04 | -8.8472E-03 | 4.4408E-04 | 1.8605E-03 | -3.1735E-03 |
| 2 | -50 | 6.4507E-03 | -9.5468E-03 | 6.0733E-03 | -5.7496E-03 | -2.912E-02 | 2.3702E-02 |
| 4 | 23.045 | 2.9759E-02 | 3.0766E-02 | -3.9498E-02 | 6.8657E-02 | -5.636E-02 | -5.0575E-04 |
| 5 | 0.56138 | 3.7403E-02 | 5.3414E-02 | -4.0337E-02 | 9.3197E-02 | -4.3382E-02 | -2.6385E-04 |
| 6 | 6.0547 | -4.8941E-02 | -2.3104E-02 | 5.1432E-02 | -7.3129E-03 | -4.6935E-02 | 3.8891E-02 |
| 7 | 2.0329 | -2.2104E-02 | -2.8834E-04 | 6.7031E-03 | 1.4227E-03 | 1.9302E-04 | -3.6898E-04 |
| 8 | -1.6798 | -1.8481E-02 | 1.2303E-02 | -4.0321E-03 | 1.7316E-04 | 2.5859E-04 | -6.1955E-05 |
| 9 | -2.7038 | -2.3692E-02 | 1.2174E-02 | -1.1857E-03 | 5.1281E-05 | -2.6199E-05 | 9.1959E-07 |
| 10 | -2.5193 | -1.9368E-02 | 7.4144E-03 | -2.9854E-04 | -9.5134E-05 | 1.1269E-05 | -3.43E-07 |
| 11 | 29367 | -2.6235E-02 | 3.6566E-03 | -4.5778E-04 | 3.2109E-05 | -2.2944E-06 | 1.5566E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface with power |  | 0.737 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 35.453 deg | 3.528 | mm | 0.0706 | printed | "y max" under Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
