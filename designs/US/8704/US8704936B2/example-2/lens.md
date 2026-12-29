# Miniature camera lens, 4 elements, 3.86 mm

- lens: US8704936B2/example-2
- source: US8704936B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.86
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 4 elements and 8
aspheric surfaces. The focal length is 3.86 mm.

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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.502 | 0.55 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -6.561 | 0.05 | air | asphere |
| 4 | -571.855 | 0.28 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.238 | 0.66 | air | asphere |
| 6 | -2.506 | 0.56 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -1.112 | 0.4 | air | asphere |
| 8 | -15.131 | 0.66 | 1.53463 / 56.22 | element 4, asphere |
| 9 | 1.757 | 0.37 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11 | -1.93085E-02 | 1.55368E-01 | -5.47918E-01 | 7.77198E-01 | -3.9217E-01 | 7.8806E-02 | -1.93827E-01 |
| 3 | -115.631 | 3.15744E-01 | -9.37683E-01 | 7.53501E-01 | 1.08033E+00 | -9.33963E-01 | -5.17483E-01 | -8.31978E-01 |
| 4 | 0 | 4.17787E-01 | -1.02008E+00 | 2.76335E-01 | 2.27888E+00 | 1.84807E-01 | -6.35248E+00 | 4.32215E+00 |
| 5 | -0.484 | 1.70593E-01 | -1.72968E-01 | -4.17115E-01 | 1.20098E+00 | 6.84735E-01 | -2.78248E+00 | 1.43567E+00 |
| 6 | -9.209 | -5.62412E-02 | 2.84353E-02 | -9.90392E-02 | 1.11819E-01 | -2.73219E-02 | 0 | 0 |
| 7 | -4.082 | -1.82329E-01 | 2.15072E-01 | -2.62143E-01 | 1.90248E-01 | -4.57476E-02 | 0 | 0 |
| 8 | -1000 | -8.31237E-02 | -5.75539E-03 | 2.09312E-02 | -6.87169E-03 | 9.501E-04 | -5.08576E-05 | 0 |
| 9 | -7.016 | -7.74929E-02 | 2.46838E-02 | -6.9888E-03 | 1.11746E-03 | -9.68984E-05 | 4.14504E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
