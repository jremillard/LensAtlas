# Wide-angle lens, 6 elements, 3.176 mm, f/2.2

- lens: US11275232B2/embodiment-3
- source: US11275232B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.176
- f_number: 2.2
- half_field_deg: 45.62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including
six lenses of ++-+-+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.176 mm at f/2.2, with a half field of 45.62 degrees.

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
- Half field: 45.625 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | air | stop in the patent, stop |
| 2 | -2.931 | 0.281 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | -1.793 | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.3 | 0.543 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 4.819 | 0.177 | air | 4 in the patent, asphere |
| 6 | 11.291 | 0.259 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 6.777 | 0.24 | air | 6 in the patent, asphere |
| 8 | -5.746 | 0.389 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.947 | 0.234 | air | 8 in the patent, asphere |
| 10 | -0.698 | 0.321 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.144 | 0.03 | air | 10 in the patent, asphere |
| 12 | 0.983 | 0.734 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.082 | 1.05 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.8156 | -1.8013E-01 | 2.0451E-01 | -3.8179E-01 | 3.3184E-01 | 2.0717E+00 | -5.7654E+00 | 4.2243E+00 |
| 3 | -8.4586 | -2.6582E-01 | 4.3217E-01 | -6.6366E-01 | 2.177E-01 | 2.0172E+00 | -4.0588E+00 | 2.4093E+00 |
| 4 | -0.93059 | 6.5931E-02 | 2.6581E-02 | -8.3786E-02 | 2.5638E-02 | -1.2638E-03 | -5.8886E-02 | 1.8083E-02 |
| 5 | -33.565 | -7.391E-02 | -1.5611E-01 | -2.6651E-02 | 1.6062E-01 | -6.6646E-02 | -5.8475E-02 | 4.262E-02 |
| 6 | 121.41 | -1.4318E-01 | -1.3965E-01 | -8.505E-02 | 1.9022E-01 | 1.6536E-01 | -5.704E-02 | -7.5053E-02 |
| 7 | 8.1558 | -5.5815E-02 | -7.3586E-02 | 1.9096E-02 | 7.2894E-02 | 1.7785E-02 | -4.7089E-02 | 3.4322E-02 |
| 8 | 27.54 | -1.0946E-01 | 3.3244E-02 | 1.474E-02 | -2.8588E-02 | -1.1085E-02 | 8.2785E-02 | -2.3556E-02 |
| 9 | 1.4545 | -9.6551E-02 | 6.2247E-02 | 2.5727E-02 | 1.2229E-02 | 1.4073E-02 | 5.4331E-03 | -2.4172E-03 |
| 10 | -4.8812 | 8.9499E-03 | -4.5397E-03 | 6.5157E-03 | -2.911E-03 | -5.277E-03 | -2.01E-03 | 1.9946E-04 |
| 11 | -5.6784 | 5.4916E-02 | -1.3242E-02 | -1.7517E-03 | -1.13E-04 | 1.2921E-04 | 3.0614E-05 | 1.1389E-05 |
| 12 | -5.3 | -6.928E-02 | 8.572E-03 | 2.9088E-04 | -2.0325E-05 | -5.1221E-06 | -2.1923E-06 | 2.8563E-07 |
| 13 | -4.0983 | -4.6942E-02 | 8.5338E-03 | -1.1886E-03 | 6.0135E-05 | 2.7149E-06 | -8.1913E-08 | -2.6581E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.176 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.625 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
