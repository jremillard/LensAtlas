# Camera lens, 13 elements, 51.6 mm, f/1.85

- lens: US12455430B2/example-9
- source: US12455430B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.6
- f_number: 1.85
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method of
manufacturing optical system". It has 13 elements and 3 aspheric surfaces. The focal length is 51.6
mm at f/1.85, with a half field of 22.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -48.06457 | 2 | 1.6727 / 32.2 | element 1 |
| 2 | 50.03333 | 2.861 | 1.94595 / 18 | element 2 |
| 3 | 105 | 2.805 | air |  |
| 4 | -226.31231 | 6.827 | 1.72916 / 54.6 | element 3 |
| 5 | -47.98013 | 0.644 | air |  |
| 6 | 36.6491 | 0.1 | 1.56093 / 36.6 | element 4, asphere |
| 7 | 36.85687 | 5.622 | 1.804 / 46.6 | element 5 |
| 8 | 217.9278 | 0.2 | air |  |
| 9 | 28.49361 | 7.332 | 1.59319 / 67.9 | element 6 |
| 10 | -161.37986 | 1.5 | 1.64769 / 33.7 | element 7 |
| 11 | 20.99038 | 5.164 | air |  |
| 12 | infinity | 10.32 | air | stop |
| 13 | infinity | 2.7 | air |  |
| 14 | -23.41799 | 1.1 | 1.64769 / 33.7 | element 8 |
| 15 | 998.77224 | 0.2 | air |  |
| 16 | 85.12299 | 5 | 1.77377 / 47.2 | element 9, asphere |
| 17 | -35.29338 | 2.485 | air | asphere |
| 18 | -73.80381 | 6.4 | 1.49782 / 82.6 | element 10 |
| 19 | -23.23519 | 6.356 | air |  |
| 20 | -177.7544 | 2.927 | 1.94595 / 18 | element 11 |
| 21 | -63.69645 | 1.9 | 1.64769 / 33.7 | element 12 |
| 22 | -482.01125 | 2.887 | air |  |
| 23 | -50.20764 | 1.9 | 1.64769 / 33.7 | element 13 |
| 24 | infinity | 10.5 | air |  |
| 25 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.74106E-07 | -3.40824E-10 | 2.15394E-12 | -1.54492E-15 |
| 16 | 0 | -1.95205E-07 | 1.94342E-08 | -8.61846E-11 | -2.07763E-13 |
| 17 | 0 | 1.47643E-05 | 2.08671E-08 | 8.44852E-11 | -6.9321E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.6 | mm | 0.206 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 22.9 deg | 21.7 | mm | 0.434 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.707 | mm | 0.0548 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 16, A4. The table gives -1.95205E-06, and this file uses -1.95205E-07
  (another power of ten). Of all changes of one number it makes the picture sharpest: the blur on
  the axis is about 31 times smaller, and over the field about 14 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, back
  focus.
- **Doubtful value** `bf` (calculated 13.6272): measured from surface 24; from surface 23 it is
  1.9/1.64769+12.554=13.707 (paraxial 13.627, rest is design/rounding).
- Corrected on 2026-12-30: the thickness of surface 21 is 1.9; the patent prints 2. US12386162B2
  prints the same lens with 1.9. Only then does the printed back focus 13.707 come out (13.708
  instead of 13.627), and the light spot in the middle shrinks from 22 to 7 micrometers.
