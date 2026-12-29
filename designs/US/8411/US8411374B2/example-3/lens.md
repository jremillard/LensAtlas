# Miniature camera lens, 5 elements, 4.84 mm

- lens: US8411374B2/example-3
- source: US8411374B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 10 aspheric surfaces. The focal length
is 4.84 mm.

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
| 1 | infinity | -0.34 | air | stop |
| 2 | 2.468 | 0.78 | 1.53368 / 55.9 | element 1, asphere |
| 3 | -8.207 | 0.16 | air | asphere |
| 4 | 14.479 | 0.32 | 1.6142 / 25.59 | element 2, asphere |
| 5 | 2.049 | 0.43 | air | asphere |
| 6 | 5.723 | 0.78 | 1.53368 / 55.9 | element 3, asphere |
| 7 | -10.799 | 0.44 | air | asphere |
| 8 | -2.625 | 0.83 | 1.53368 / 55.9 | element 4, asphere |
| 9 | -1.206 | 0.68 | air | asphere |
| 10 | -6.231 | 0.43 | 1.53368 / 55.9 | element 5, asphere |
| 11 | 2.11 | 0.58 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.606 | 1.16998E-02 | -1.46368E-03 | 3.8612E-03 | 0 | 0 |
| 3 | -277.062 | 2.12171E-02 | -4.10754E-03 | 4.17051E-03 | 0 | 0 |
| 4 | 25.139 | -9.38778E-03 | -2.43793E-04 | -1.04062E-03 | -1.11891E-03 | 0 |
| 5 | 0.292 | -9.01873E-02 | 5.45676E-02 | -2.55743E-02 | 3.9776E-03 | 0 |
| 6 | 0 | -3.3734E-02 | -2.73158E-03 | 5.25322E-03 | -5.22112E-04 | 0 |
| 7 | 0 | -3.29523E-02 | 1.57911E-02 | -1.04174E-02 | 2.3375E-03 | 0 |
| 8 | 0.792 | -3.07059E-02 | 4.56142E-02 | -1.24436E-02 | 2.25572E-03 | -1.58094E-04 |
| 9 | -1.324 | 2.65702E-02 | -1.34232E-02 | 6.59309E-03 | -1.38976E-04 | -1.37537E-04 |
| 10 | 4.805 | 1.1747E-02 | -9.9636E-03 | 1.36952E-03 | 6.54083E-05 | -1.29532E-05 |
| 11 | -8.831 | -2.31969E-02 | 2.64634E-03 | -5.61449E-04 | 7.28908E-05 | -3.62569E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the plots of the patent are labelled with this F-number.
