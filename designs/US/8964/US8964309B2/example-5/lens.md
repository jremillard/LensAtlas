# Miniature camera lens, 5 elements, 3 mm

- lens: US8964309B2/example-5
- source: US8964309B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3 mm.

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
- Field: image heights up to 2.9.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.12 | air | stop |
| 2 | 1.585 | 0.41 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -10.824 | 0.06 | air | asphere |
| 4 | -13.034 | 0.27 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.555 | 0.15 | air | asphere |
| 6 | 2.867 | 0.33 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 12.458 | 0.55 | air | asphere |
| 8 | -4.876 | 0.45 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.86 | 0.32 | air | asphere |
| 10 | -3.612 | 0.32 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.011 | 0.5 | air | asphere |
| 12 | infinity | 0.26 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.073 | 8.76209E-03 | -7.25425E-02 | 6.10672E-02 | -2.51086E-01 | 0 | 0 |
| 3 | -1000.001 | -1.12976E-01 | 2.79879E-01 | -7.13697E-01 | 3.77493E-01 | 0 | 0 |
| 4 | -130.429 | -2.31373E-02 | 4.04022E-01 | -9.44659E-01 | 7.63108E-01 | 0 | 0 |
| 5 | -34.882 | 1.49784E-01 | 2.11604E-02 | -7.41582E-02 | -6.40844E-02 | 1.04104E-01 | 0 |
| 6 | -52.517 | 7.38904E-03 | -1.57116E-01 | 2.43176E-01 | -8.85103E-02 | 0 | 0 |
| 7 | -233.333 | -9.77744E-02 | 3.08571E-02 | -1.36299E-01 | 1.68079E-01 | 0 | 0 |
| 8 | 0.046 | -4.32704E-02 | 2.68741E-02 | 3.89143E-03 | -4.89829E-02 | 2.03943E-02 | 0 |
| 9 | -3.342 | -6.43478E-02 | 5.24999E-02 | 3.5571E-02 | -3.00506E-02 | 4.50924E-03 | 0 |
| 10 | -23.956 | -7.41601E-02 | 2.80861E-02 | -1.41471E-03 | -6.2079E-04 | 5.87399E-06 | 8.77005E-06 |
| 11 | -7.942 | -6.68442E-02 | 2.74957E-02 | -7.35357E-03 | 9.59897E-04 | -4.95328E-05 | -6.25941E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
