# Miniature camera lens, 3 elements, 3.83 mm, f/2.75

- lens: US10031317B2/embodiment-12
- source: US10031317B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.75
- half_field_deg: 17.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.83 mm at
f/2.75, with a half field of 17.8 degrees.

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
- Half field: 17.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.325 | air | stop |
| 2 | 0.916 | 0.551 | 1.53 / 55.8 | element 1, asphere |
| 3 | 28.331 | 0.08 | air | asphere |
| 4 | 3.64 | 0.313 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.938 | 0.633 | air | asphere |
| 6 | -1.494 | 0.527 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.524 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 1.244 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.66938 | 9.4013E-02 | 3.2108E-01 | -8.8168E-01 | 1.9267E+00 | -9.7768E-01 | 0 |
| 3 | 90 | -4.105E-02 | 2.5273E-02 | 4.9037E-02 | 1.5435E+00 | -3.5313E+00 | 0 |
| 4 | -69.099 | -1.3234E-01 | -1.4519E-01 | 4.415E-01 | 1.8095E+00 | -6.8589E+00 | 0 |
| 5 | -20.744 | 2.8377E+00 | -2.1851E+01 | 1.4515E+02 | -5.7798E+02 | 1.2667E+03 | -1.0836E+03 |
| 6 | 2.3276 | -1.6915E-01 | -6.2761E-01 | 3.0321E+00 | -9.2903E+00 | 5.9049E+00 | 1.4239E+01 |
| 7 | -0.07781 | -8.564E-02 | -2.6569E-01 | 7.386E-01 | -1.485E+00 | 1.2989E+00 | -4.4284E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 20.22 | mm | 0.162 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
