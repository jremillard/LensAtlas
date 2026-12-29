# Miniature camera lens, 5 elements, 4.83 mm

- lens: US8411374B2/example-7
- source: US8411374B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.83 mm.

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
- Field: image heights up to 3.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 2.386 | 0.7 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -571.375 | 0.22 | air | asphere |
| 4 | 10.074 | 0.33 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.336 | 0.34 | air | asphere |
| 6 | 6.064 | 0.93 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -23.008 | 0.64 | air | asphere |
| 8 | -10.077 | 0.88 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -1.086 | 0.3 | air | asphere |
| 10 | -2.785 | 0.6 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.678 | 0.64 | air | asphere |
| 12 | infinity | 0.31 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.249 | 1.1016E-02 | 8.20823E-04 | 5.50513E-03 | -1.85121E-03 | 0 | 0 |
| 3 | -26514025.924 | 2.12839E-02 | -5.23285E-03 | 8.55987E-03 | -8.70789E-03 | 0 | 0 |
| 4 | -164.761 | -1.94228E-02 | 6.68562E-03 | -1.18031E-02 | -5.29881E-03 | 0 | 0 |
| 5 | -0.208 | -5.669E-02 | 4.75946E-02 | -3.27933E-02 | 7.52633E-03 | 0 | 0 |
| 6 | -56.276 | 6.94093E-03 | -8.36869E-03 | 6.12755E-03 | -1.68376E-03 | 0 | 0 |
| 7 | -25.303 | -1.9366E-02 | -5.68041E-04 | -3.64395E-03 | 6.97591E-04 | 0 | 0 |
| 8 | -2.998 | -3.76355E-02 | 2.25529E-02 | -6.08409E-03 | 4.60417E-04 | -2.80926E-06 | 0 |
| 9 | -2.886 | -1.7157E-02 | -2.18361E-03 | 7.3668E-03 | -1.68801E-03 | 1.07135E-04 | 0 |
| 10 | -18.428 | -9.35235E-03 | -1.21051E-03 | 4.45736E-04 | 2.08995E-06 | -2.43601E-06 | -1.25165E-07 |
| 11 | -8.658 | -1.81209E-02 | 2.40699E-03 | -2.77762E-04 | 1.50833E-05 | -6.96316E-07 | 3.06251E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
