# Wide-angle lens, 5 elements, 4 mm, f/1.59

- lens: US12704698B2/embodiment-1
- source: US12704698B2
- example: Embodiment 1, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.59
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by DENSO CORPORATION from the patent "Imaging optical system". It has 5 elements
and 10 aspheric surfaces. The focal length is 4 mm at f/1.59, with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.248 | 1.297 | 1.545 / 56.003 | element 1, asphere |
| 2 | 2.471 | 3.755 | air | asphere |
| 3 | -300 | 2.961 | 1.64 / 23.529 | element 2, asphere |
| 4 | -9.674 | 0.695 | air | asphere |
| 5 | infinity | 0.063 | air | stop |
| 6 | 10.309 | 2.935 | 1.545 / 56.003 | element 3, asphere |
| 7 | -7.855 | 0.849 | air | asphere |
| 8 | -14.219 | 1.801 | 1.661 / 20.373 | element 4, asphere |
| 9 | 5.61 | 0.119 | air | asphere |
| 10 | 6.701 | 4.332 | 1.729 / 54.041 | element 5, asphere |
| 11 | -6.873 | 1 | air | asphere |
| 12 | infinity | 0.4 | 1.517 / 64.167 |  |
| 13 | infinity | 4.737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.0266E-03 | 1.783E-05 | -1.8691E-07 | 8.0147E-10 | -1.7266E-13 |
| 2 | -0.60885 | 2.092E-04 | -2.4521E-05 | -4.1889E-06 | -3.7876E-08 | 7.9668E-09 |
| 3 | 0 | 3.9984E-04 | 4.5908E-05 | -6.5752E-06 | 6.5072E-07 | 4.2775E-09 |
| 4 | 0 | 2.1563E-03 | -1.396E-04 | 4.8768E-06 | 5.6426E-07 | 5.8054E-09 |
| 6 | 0 | 2.9131E-03 | -2.4005E-04 | 1.8024E-05 | -7.871E-07 | 3.0279E-10 |
| 7 | 0 | -1.4172E-03 | -8.0451E-05 | 1.296E-05 | -6.6557E-07 | 9.0201E-10 |
| 8 | 0 | -5.1725E-03 | -7.2652E-05 | 3.5759E-06 | 5.7384E-08 | 2.3549E-09 |
| 9 | 0 | -3.8068E-03 | 8.6679E-05 | -1.9849E-06 | 1.0863E-08 | 2.1047E-10 |
| 10 | 0 | -1.6058E-03 | 1.7445E-05 | 3.0821E-07 | -1.0736E-08 | 2.5915E-11 |
| 11 | 0 | 6.3988E-04 | 2.1635E-06 | 1.3236E-06 | -1.354E-08 | -4.9893E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
