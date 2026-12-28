# Miniature camera lens, 5 elements, 3.01 mm, f/2.35

- lens: US9182572B2/embodiment-6
- source: US9182572B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.01
- f_number: 2.35
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 3.01 mm at f/2.35, with a half field of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.28 | 0.406 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.142 | 0.272 | air | asphere |
| 4 | -1.836 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -6.686 | 0.069 | air | asphere |
| 6 | 1.492 | 0.404 | 1.544 / 55.9 | element 3, asphere |
| 7 | 16.629 | 0.432 | air | asphere |
| 8 | -0.694 | 0.261 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.092 | 0.03 | air | asphere |
| 10 | 1.105 | 0.737 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.202 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.9732 | 5.0838E-03 | 4.4778E-01 | -2.7626E+00 | 7.2442E+00 | -9.4687E+00 | 3.6142E+00 | 0 |
| 3 | -10.565 | -2.2468E-02 | -1.3626E+00 | 8.4128E+00 | -3.4146E+01 | 6.5373E+01 | -4.703E+01 | 0 |
| 4 | -1.2434 | -1.4009E-01 | -4.8567E-01 | 3.6662E+00 | -1.339E+01 | 2.8719E+01 | -1.8653E+01 | -5.5276E+00 |
| 5 | 11.862 | -4.6611E-01 | 4.6435E-01 | 1.7298E+00 | -4.0873E+00 | 1.2621E+00 | 1.0066E+01 | -1.0116E+01 |
| 6 | -9.14 | -1.0655E-01 | -1.0257E-01 | 6.4229E-01 | -1.3236E+00 | 1.0344E+00 | -2.1051E-01 | -8.0373E-02 |
| 7 | -99 | 2.9093E-01 | -9.1297E-01 | 1.3135E+00 | -1.1162E+00 | 3.9951E-01 | 4.0315E-02 | -4.7085E-02 |
| 8 | -5.6877 | 9.6013E-02 | -7.0563E-01 | 1.6624E+00 | -1.7358E+00 | 9.4865E-01 | -2.6695E-01 | 3.0336E-02 |
| 9 | -4.0981 | 6.3184E-02 | -4.8268E-01 | 1.1195E+00 | -1.0135E+00 | 4.5875E-01 | -1.0487E-01 | 9.6954E-03 |
| 10 | -8.8871 | -2.6442E-01 | 2.2161E-01 | -1.3279E-01 | 5.3631E-02 | -1.2915E-02 | 1.663E-03 | -8.8203E-05 |
| 11 | -5.2901 | -1.3E-01 | 7.968E-02 | -3.8958E-02 | 1.2383E-02 | -2.4592E-03 | 2.7276E-04 | -1.2566E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.01 | mm | 0.012 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.95 | mm | 0.0316 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.18 | mm | 0.0494 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
