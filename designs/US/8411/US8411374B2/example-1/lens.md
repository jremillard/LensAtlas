# Miniature camera lens, 5 elements, 4.83 mm

- lens: US8411374B2/example-1
- source: US8411374B2
- example: Example 1, TABLE-US-00001 in text.md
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
| 1 | infinity | -0.35 | air | stop |
| 2 | 2.44 | 0.77 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -10.477 | 0.13 | air | asphere |
| 4 | 7.505 | 0.32 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 2.024 | 0.48 | air | asphere |
| 6 | 23.914 | 0.83 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -5.586 | 0.58 | air | asphere |
| 8 | -2.723 | 0.64 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.196 | 0.6 | air | asphere |
| 10 | -7.646 | 0.44 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 1.971 | 0.58 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.61 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.599 | 1.12317E-02 | 3.48314E-03 | 2.02768E-03 | 0 | 0 |
| 3 | -576.615 | 1.24154E-02 | 1.88361E-02 | -1.31275E-02 | 0 | 0 |
| 4 | -10.712 | -1.53575E-02 | 2.10836E-03 | -7.90012E-03 | -4.54582E-03 | 0 |
| 5 | 0.131 | -7.54593E-02 | 4.52138E-02 | -2.84244E-02 | 5.5979E-03 | 0 |
| 6 | 0 | -2.24096E-02 | -5.07084E-03 | 6.52322E-03 | -1.63989E-03 | 0 |
| 7 | 0 | -3.24487E-02 | 1.44236E-02 | -1.10883E-02 | 1.77374E-03 | 0 |
| 8 | 0.919 | -3.67292E-02 | 4.38769E-02 | -1.35498E-02 | 1.92171E-03 | 2.23362E-05 |
| 9 | -1.23 | 3.10799E-02 | -1.28481E-02 | 5.50506E-03 | -1.42205E-04 | -7.64155E-05 |
| 10 | 7.565 | 6.14383E-03 | -9.94886E-03 | 1.37642E-03 | 1.88012E-05 | -5.36749E-06 |
| 11 | -8.218 | -2.32099E-02 | 2.66597E-03 | -5.6733E-04 | 6.24114E-05 | -2.69932E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
