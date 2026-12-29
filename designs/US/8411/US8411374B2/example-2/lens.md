# Miniature camera lens, 5 elements, 4.83 mm

- lens: US8411374B2/example-2
- source: US8411374B2
- example: Example 2, TABLE-US-00002 in text.md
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
- Field: image heights up to 3.74.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.31 | air | stop |
| 2 | 2.641 | 0.77 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -6.951 | 0.17 | air | asphere |
| 4 | 11.891 | 0.32 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 2.044 | 0.41 | air | asphere |
| 6 | 6.552 | 0.77 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -9.219 | 0.52 | air | asphere |
| 8 | -2.586 | 0.75 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.178 | 0.57 | air | asphere |
| 10 | -6.217 | 0.56 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 2.099 | 0.58 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.897 | 9.37088E-03 | -1.00458E-03 | 2.75896E-03 | 0 | 0 |
| 3 | -160.384 | 1.74714E-02 | -3.14751E-03 | 3.62813E-03 | 0 | 0 |
| 4 | 34.466 | -1.09321E-02 | 4.45947E-03 | -4.64501E-03 | 6.44346E-04 | 0 |
| 5 | 0.088 | -8.74463E-02 | 5.0931E-02 | -2.36496E-02 | 3.95168E-03 | 0 |
| 6 | 0 | -3.03462E-02 | -3.32371E-03 | 4.95235E-03 | -2.82618E-04 | 0 |
| 7 | 0 | -3.0071E-02 | 1.58202E-02 | -1.11251E-02 | 2.5802E-03 | 0 |
| 8 | 0.77 | -3.12677E-02 | 4.48383E-02 | -1.24677E-02 | 2.40034E-03 | -1.87309E-04 |
| 9 | -1.402 | 2.39508E-02 | -1.37276E-02 | 6.80327E-03 | -1.59985E-04 | -1.35344E-04 |
| 10 | 5.099 | 1.71397E-02 | -1.05561E-02 | 1.20948E-03 | 2.5881E-05 | -2.9353E-06 |
| 11 | -9.742 | -1.9408E-02 | 2.38798E-03 | -6.01021E-04 | 7.14531E-05 | -3.32052E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
