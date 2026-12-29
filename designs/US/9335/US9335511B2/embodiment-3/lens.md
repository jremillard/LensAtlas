# Miniature camera lens, 5 elements, 4.16 mm, f/2.2

- lens: US9335511B2/embodiment-3
- source: US9335511B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.16
- f_number: 2.2
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
5 elements and 10 aspheric surfaces. The focal length is 4.16 mm at f/2.2, with a half field of 35.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.436 | 0.64 | 1.544 / 56.1 | element 1, asphere |
| 2 | 6.63 | 0.08 | air | asphere |
| 3 | 3.358 | 0.27 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.706 | 0.45 | air | asphere |
| 5 | 13.188 | 0.48 | 1.544 / 56.1 | element 3, asphere |
| 6 | -3.79 | 0.22 | air | asphere |
| 7 | -1.061 | 0.33 | 1.614 / 25.6 | element 4, asphere |
| 8 | -1.207 | 0.28 | air | asphere |
| 9 | 4.924 | 0.96 | 1.544 / 56.1 | element 5, asphere |
| 10 | 1.883 | 0.17 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.04734 | 1.039E-02 | 9.817E-03 | 1.128E-02 | -3.62E-03 | 3.154E-03 | 1.005E-02 |
| 2 | 0 | -1.48E-01 | 3.499E-01 | -4.657E-01 | 4.167E-01 | -1.825E-01 | -9.593E-11 |
| 3 | 0 | -2.849E-01 | 4.791E-01 | -5.55E-01 | 4.056E-01 | -1.943E-01 | 7.842E-11 |
| 4 | 1.916 | -1.879E-01 | 2.221E-01 | -1.494E-01 | -3.436E-02 | 3.671E-02 | 5.422E-11 |
| 5 | 0 | -5.424E-02 | 1.372E-02 | -1.117E-01 | 1.591E-01 | -7.781E-02 | -6.676E-03 |
| 6 | 0 | 2.355E-02 | 1.825E-02 | -9.312E-02 | 9.1E-02 | -3.215E-02 | -2.116E-03 |
| 7 | -3.555 | 3.317E-02 | 6.449E-02 | -2.497E-02 | 1.728E-02 | -2.03E-02 | 5.935E-03 |
| 8 | -3.212 | -3.105E-02 | 5.708E-02 | 1.093E-02 | -6.751E-03 | -3.138E-03 | 1.104E-03 |
| 9 | -17.56 | -1.831E-01 | 9.539E-02 | -3.645E-02 | 1.111E-02 | -1.95E-03 | 1.375E-04 |
| 10 | -8.176 | -7.204E-02 | 2.713E-02 | -8.822E-03 | 1.803E-03 | -2.12E-04 | 1.069E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.16 | mm | 0.0166 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.23 | mm | 0.0258 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.31 | mm | 0.0505 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.17 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element4` (calculated -101.936): printed -100.00, table gives -101.9
  (rounded on a weak element).
- **Doubtful value** `bf` (calculated 1.16067): BFL 1.17 is the sum of the printed spaces
  0.17+0.30+0.70; the paraxial focus lies 0.009 short of it.
