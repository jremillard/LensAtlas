# Wide-angle lens, 4 elements, 2.28 mm, f/2.6

- lens: US9798105B2/embodiment-4
- source: US9798105B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.28
- f_number: 2.6
- half_field_deg: 64
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.28 mm at f/2.6, with a half field of 64 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.462 | 2.322 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3.156 | 1.896 | air | asphere |
| 3 | -5.414 | 2.4 | 1.66 / 20.4 | element 2, asphere |
| 4 | 19.505 | 0.086 | air | asphere |
| 5 | infinity | 0.105 | air | stop |
| 6 | 1.555 | 1.21 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.239 | 0.099 | air | asphere |
| 8 | 64.253 | 0.397 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.591 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.25 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.779 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -22.193 | 6.458E-03 | -3.5545E-04 | 7.9016E-06 | -4.6917E-08 | 0 |
| 2 | -16.814 | 7.9733E-02 | -1.1795E-02 | 2.0732E-03 | 0 | 0 |
| 3 | -1 | -8.9561E-03 | -5.7226E-03 | 1.7703E-03 | -1.7117E-04 | 0 |
| 4 | 50 | -1.3848E-01 | 1.6889E-01 | -1.1851E-01 | 4.9522E-02 | 0 |
| 6 | -3.0552 | -1.0762E-01 | 9.7014E-02 | -9.5554E-02 | 0 | 0 |
| 7 | -1.7428 | 2.5865E-02 | -1.227E-01 | 8.9847E-02 | -4.0775E-02 | 0 |
| 8 | 1.9139 | -1.6951E-01 | 1.092E-01 | -2.6559E-02 | 7.4157E-03 | 3.1663E-04 |
| 9 | -7.7905 | -5.4104E-02 | 8.3962E-02 | -3.4515E-02 | 1.3348E-02 | -2.1324E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.86 | mm | 0.0549 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.58 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
