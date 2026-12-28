# Miniature camera lens, 4 elements, 8.61 mm, f/2.69

- lens: US10306031B2/embodiment-1
- source: US10306031B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.69
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 8.61 mm at f/2.69, with a half field of 16.1 degrees.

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
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.525 | air | stop |
| 2 | 2.398 | 1.8 | 1.545 / 56.1 | element 1, asphere |
| 3 | 100 | 0.212 | air | asphere |
| 4 | -3.126 | 0.405 | 1.66 / 20.4 | element 2, asphere |
| 5 | 163.427 | 0.432 | air | asphere |
| 6 | 6.142 | 0.776 | 1.66 / 20.4 | element 3, asphere |
| 7 | -4.463 | 0.212 | air | asphere |
| 8 | -1.292 | 0.352 | 1.642 / 22.5 | element 4, asphere |
| 9 | -2.304 | 3.8 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.611 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.39766 | -4.9458E-04 | 1.3993E-03 | -2.4923E-03 | 9.2391E-04 | -2.1182E-04 | 0 | 0 |
| 3 | -90 | 3.3713E-02 | -2.9513E-02 | -1.0872E-02 | 1.214E-02 | -3.5758E-03 | 3.6449E-04 | 0 |
| 4 | -0.1997 | 1.9467E-01 | -1.5772E-01 | 1.0809E-01 | -4.7836E-02 | 1.2697E-02 | -1.5337E-03 | 0 |
| 5 | 90 | 1.1646E-01 | -8.2102E-02 | 2.9476E-02 | 4.3476E-02 | -4.0679E-02 | 1.2412E-02 | 0 |
| 6 | -16.777 | -7.8649E-02 | 1.6131E-03 | -7.3479E-02 | 8.5714E-02 | -5.4518E-02 | 1.5557E-02 | 0 |
| 7 | 6.0454 | -7.6269E-02 | 3.0657E-02 | -7.1273E-02 | 7.1082E-02 | -3.2926E-02 | 6.7068E-03 | 0 |
| 8 | -0.50417 | 9.879E-02 | 4.0071E-02 | -1.1416E-01 | 1.0854E-01 | -5.819E-02 | 1.8614E-02 | -2.5615E-03 |
| 9 | 0.57788 | 1.0138E-01 | 9.0112E-03 | -4.3024E-02 | 3.181E-02 | -1.4439E-02 | 4.0367E-03 | -4.9392E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.48 | mm | 0.0358 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.31 | mm | 0.0425 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
