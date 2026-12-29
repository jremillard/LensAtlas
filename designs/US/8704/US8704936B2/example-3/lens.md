# Miniature camera lens, 4 elements, 4.01 mm

- lens: US8704936B2/example-3
- source: US8704936B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image forming optical system, image
pickup apparatus using the same, and information processing apparatus". It has 4 elements and 8
aspheric surfaces. The focal length is 4.01 mm.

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
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.618 | 0.57 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -7.207 | 0.05 | air | asphere |
| 4 | 228.031 | 0.31 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.396 | 0.63 | air | asphere |
| 6 | -2.572 | 0.59 | 1.53463 / 56.22 | element 3, asphere |
| 7 | -1.212 | 0.4 | air | asphere |
| 8 | 17.891 | 0.75 | 1.53463 / 56.22 | element 4, asphere |
| 9 | 1.636 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.11 | -1.48295E-02 | 9.40672E-02 | -2.81596E-01 | 3.31236E-01 | -1.34793E-01 | 2.40126E-02 | -5.21207E-02 |
| 3 | -115.631 | 2.36954E-01 | -5.81551E-01 | 3.83617E-01 | 4.5329E-01 | -3.31586E-01 | -1.49716E-01 | -1.86925E-01 |
| 4 | 0 | 3.12217E-01 | -6.36115E-01 | 1.41947E-01 | 9.67935E-01 | 6.57894E-02 | -1.84299E+00 | 1.01946E+00 |
| 5 | -0.484 | 1.27892E-01 | -1.06713E-01 | -2.15294E-01 | 5.05482E-01 | 2.37596E-01 | -8.02847E-01 | 3.55007E-01 |
| 6 | -9.209 | -3.98414E-02 | 1.61549E-02 | -5.18492E-02 | 4.69838E-02 | -9.79313E-03 | 0 | 0 |
| 7 | -4.082 | -1.397E-01 | 1.33882E-01 | -1.34023E-01 | 8.09145E-02 | -1.59378E-02 | 0 | 0 |
| 8 | -1000 | -6.25693E-02 | -3.65916E-03 | 1.07249E-02 | -2.91644E-03 | 3.33416E-04 | -1.43173E-05 | 0 |
| 9 | -7.016 | -5.82346E-02 | 1.55767E-02 | -3.5704E-03 | 4.73891E-04 | -3.41308E-05 | 1.161E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
