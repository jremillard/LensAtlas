# Miniature camera lens, 3 elements, 2.31 mm, f/2.2

- lens: US11209619B2/embodiment-5
- source: US11209619B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.31
- f_number: 2.2
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optrics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.31 mm at f/2.2, with a half field of
38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop in the patent, stop |
| 2 | 1.153 | 0.496 | 1.5446 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 11.663 | 0.323 | air | 2 in the patent, asphere |
| 4 | -0.889 | 0.192 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | -1.28 | 0.328 | air | 4 in the patent, asphere |
| 6 | 1.084 | 0.638 | 1.5352 / 56.12 | 5 in the patent, element 3, asphere |
| 7 | 1.323 | 0.584 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.176 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7453 | 4.0842E-01 | -8.9399E+00 | 1.0295E+02 | -6.4754E+02 | 2.2604E+03 | -4.1784E+03 | 3.1972E+03 |
| 3 | -999.96 | -8.8944E-01 | 1.2124E+01 | -1.5372E+02 | 1.1126E+03 | -4.7841E+03 | 1.127E+04 | -1.1101E+04 |
| 4 | 0.54854 | -2.7589E+00 | 3.1901E+01 | -2.5834E+02 | 1.4282E+03 | -4.4336E+03 | 7.3175E+03 | -5.2542E+03 |
| 5 | -0.16937 | -1.8643E+00 | 9.3025E+00 | -1.0826E+01 | -1.1677E+02 | 7.9707E+02 | -1.8339E+03 | 1.4512E+03 |
| 6 | -9.1243 | -2.7357E-01 | 4.5155E-02 | 3.1679E-01 | -3.3337E-01 | 1.1781E-01 | -5.5969E-03 | -3.0688E-03 |
| 7 | -0.86872 | -4.051E-01 | 1.2962E-01 | 1.4289E-01 | -2.4949E-01 | 1.6279E-01 | -5.1094E-02 | 6.2502E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.31 | mm | 0.00924 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 1.851 | mm | 0.037 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
