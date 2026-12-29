# Miniature camera lens, 5 elements, 4.09 mm

- lens: US8203796B2/example-5
- source: US8203796B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image pickup optical system and
image pickup apparatus using the same". It has 5 elements and 9 aspheric surfaces. The focal length
is 4.09 mm.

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
| 1 | infinity | -0.1 | air | stop |
| 2 | 1.566 | 0.55 | 1.54454 / 55.93 | element 1, asphere |
| 3 | -13.551 | 0.06 | air | asphere |
| 4 | 6.44 | 0.33 | 1.63494 / 23.91 | element 2, asphere |
| 5 | 1.754 | 0.33 | air | asphere |
| 6 | -10.574 | 0.47 | 1.53071 / 55.71 | element 3 |
| 7 | -3.536 | 0.43 | air | asphere |
| 8 | -2.442 | 0.57 | 1.54454 / 55.93 | element 4, asphere |
| 9 | -1.247 | 0.7 | air | asphere |
| 10 | -1.071 | 0.41 | 1.54454 / 55.93 | element 5, asphere |
| 11 | -4.779 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.118 | 3.51981E-03 | 3.15415E-04 | 2.85742E-02 | 0 | 0 |
| 3 | -49.163 | 9.91226E-02 | -1.01062E-01 | 1.87672E-01 | 0 | 0 |
| 4 | 6.287 | 4.22317E-02 | -1.4276E-01 | 2.38264E-01 | -3.19567E-02 | 0 |
| 5 | 1.391 | -6.20887E-02 | 2.25292E-02 | -9.94067E-02 | 1.30287E-01 | 0 |
| 7 | -3.816 | 1.98999E-02 | -5.49857E-02 | 2.7322E-02 | 1.14483E-02 | 0 |
| 8 | 1.87 | -5.96485E-02 | 1.39147E-01 | -1.30303E-01 | 4.49195E-02 | 0 |
| 9 | -0.461 | -2.79628E-03 | 1.03908E-01 | -3.66048E-02 | 6.17661E-03 | 0 |
| 10 | -1.885 | 5.81773E-02 | -6.68551E-03 | 1.3008E-04 | 8.02451E-06 | 8.92094E-07 |
| 11 | -150.548 | -1.68889E-02 | 5.44836E-04 | -5.25831E-04 | 1.26296E-04 | -1.02406E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
- Aperture: the text prints this F-number.
