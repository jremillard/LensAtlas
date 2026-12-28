# Miniature camera lens, 4 elements, 2.15 mm, f/2.6

- lens: US8411377B2/table-4
- source: US8411377B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.15
- f_number: 2.6
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 2.15 mm at f/2.6,
with a half field of 38.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.44214 | 0.307 | 1.53 / 55.8 | element 1, asphere |
| 2 | 17.6362 | 0.02 | air | asphere |
| 3 | infinity | 0.092 | air | stop |
| 4 | 2.28079 | 0.275 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.1124 | 0.428 | air | asphere |
| 6 | -1.18956 | 0.582 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.45439 | 0.05 | air | asphere |
| 8 | 1.2858 | 0.25 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.44563 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -9.87207 | -1.05801E-01 | -7.80079E-01 | 3.75463E+00 | -1.79611E+01 | 2.98714E+01 | -2.25255E+01 |
| 2 | 0 | -7.13653E-01 | 1.00465E+00 | -1.55168E+01 | 6.97215E+01 | -9.48085E+01 | -5.08204E+01 |
| 4 | -1 | -4.84988E-01 | -1.3814E+00 | 3.20408E+00 | -1.93736E+01 | 1.41313E+02 | -3.61806E+02 |
| 5 | 2.84036 | -9.5933E-03 | -9.70648E-01 | 8.58235E-01 | 1.97321E+00 | -1.44593E+01 | 1.82618E+01 |
| 6 | -9.9281 | -7.13659E-01 | 3.28742E+00 | -1.75298E+01 | 5.16226E+01 | -7.44402E+01 | 4.22143E+01 |
| 7 | -3.7587 | -8.44327E-01 | 1.88249E+00 | -3.95821E+00 | 4.10432E+00 | -1.21748E+00 | 1.81894E-02 |
| 8 | -0.216417 | -5.68142E-01 | 4.04659E-01 | -2.59138E-01 | -3.76484E-02 | 1.75635E-01 | -8.24129E-02 |
| 9 | -4.98165 | -1.88842E-01 | 1.29427E-01 | -1.03299E-01 | 5.31076E-02 | -1.36275E-02 | 5.31458E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.15 | mm | 0.0086 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.31 | mm | 0.0425 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.94 | mm | 0.0715 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.06 | mm | 0.00848 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.22 | mm | 0.00976 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
