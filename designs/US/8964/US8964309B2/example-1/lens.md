# Miniature camera lens, 5 elements, 3.91 mm

- lens: US8964309B2/example-1
- source: US8964309B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 3.91 mm.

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
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.669 | 0.51 | 1.53463 / 56.22 | element 1, asphere |
| 3 | -27.811 | 0.07 | air | asphere |
| 4 | 11.801 | 0.29 | 1.61417 / 25.64 | element 2, asphere |
| 5 | 2.16 | 0.31 | air | asphere |
| 6 | 2.422 | 0.35 | 1.53463 / 56.22 | element 3, asphere |
| 7 | 3.042 | 0.52 | air | asphere |
| 8 | -2.671 | 0.6 | 1.53463 / 56.22 | element 4, asphere |
| 9 | -0.909 | 0.12 | air | asphere |
| 10 | -31.972 | 0.67 | 1.53463 / 56.22 | element 5, asphere |
| 11 | 1.21 | 0.64 | air | asphere |
| 12 | infinity | 0.26 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.631 | 2.05834E-02 | -7.35673E-02 | 1.12045E-01 | -1.3054E-01 | 0 | 0 |
| 3 | 1 | -9.3374E-02 | 2.45901E-01 | -4.49784E-01 | 1.9514E-01 | 0 | 0 |
| 4 | -501.082 | -1.22336E-01 | 4.62279E-01 | -7.30892E-01 | 4.11977E-01 | 0 | 0 |
| 5 | -16.322 | 5.18777E-02 | 1.40176E-01 | -1.73096E-01 | 2.48997E-02 | 6.15146E-02 | 0 |
| 6 | -22.814 | 2.78876E-02 | -1.30236E-01 | 1.05848E-01 | -3.56783E-02 | 0 | 0 |
| 7 | -3.892 | -3.88629E-02 | -4.23099E-03 | -2.70217E-02 | 2.38943E-02 | 0 | 0 |
| 8 | -0.03 | -4.61816E-03 | 7.10804E-02 | -1.35555E-02 | -3.41211E-02 | 1.42784E-02 | 0 |
| 9 | -3.219 | -9.29026E-02 | 7.40535E-02 | 2.35225E-02 | -2.46308E-02 | 4.16669E-03 | 0 |
| 10 | -120.055 | -3.76799E-02 | 1.61016E-02 | -1.38734E-03 | -2.37327E-04 | 3.89792E-05 | -1.48123E-06 |
| 11 | -8.029 | -6.00807E-02 | 2.05355E-02 | -5.25042E-03 | 7.62193E-04 | -5.19898E-05 | 8.77884E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
