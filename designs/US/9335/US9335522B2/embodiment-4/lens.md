# Miniature camera lens, 6 elements, 3.71 mm, f/2.4

- lens: US9335522B2/embodiment-4
- source: US9335522B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.4
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.71 mm at f/2.4, with a half field of 43.6 degrees.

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
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.57 | 0.305 | 1.535 / 55.7 | element 1, asphere |
| 2 | 3.323 | 0.06 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 2.496 | 0.441 | 1.535 / 55.7 | element 2, asphere |
| 5 | 4.067 | 0.323 | air | asphere |
| 6 | 11.99 | 0.984 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.187 | 0.474 | air | asphere |
| 8 | -0.767 | 0.433 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.73 | 0.052 | air | asphere |
| 10 | 2.114 | 1 | 1.53 / 55.8 | element 5, asphere |
| 11 | -21.5 | 0.087 | air | asphere |
| 12 | 0.977 | 0.433 | 1.53 / 55.8 | element 6, asphere |
| 13 | 0.833 | 0.9 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.402 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.73483 | -1.8365E-02 | 2.3522E-02 | 9.3874E-03 | -2.3018E-02 | -4.4324E-03 | 0 | 0 |
| 2 | -62.151 | -3.9384E-02 | 1.9536E-02 | -2.2722E-02 | -2.745E-02 | 3.0328E-06 | 0 | 0 |
| 4 | -22.051 | -9.5238E-02 | 1.2462E-02 | -2.9097E-02 | -2.4403E-02 | 2.8231E-09 | 0 | 0 |
| 5 | -16.903 | -8.0119E-02 | 5.9033E-03 | -2.8684E-02 | 4.1149E-02 | -1.158E-02 | 0 | 0 |
| 6 | 73.738 | -4.8232E-02 | -3.6564E-02 | 6.7237E-02 | -1.0805E-01 | 8.0225E-02 | -1.9426E-02 | 0 |
| 7 | 1.0974 | -1.184E-02 | -4.039E-02 | 4.0044E-02 | -2.3196E-02 | -2.4414E-04 | 3.5273E-03 | -4.9937E-05 |
| 8 | -1.1355 | 1.9355E-01 | -2.9404E-01 | 2.941E-01 | -2.0334E-01 | 7.8744E-02 | -1.184E-02 | 4.23E-05 |
| 9 | -1.0963 | -8.1817E-03 | 1.1864E-02 | -1.2847E-02 | 7.7092E-03 | -2.0985E-03 | 2.3793E-04 | 0 |
| 10 | -8.6776 | 3.7464E-02 | -1.2502E-02 | 4.2837E-04 | 1.3011E-04 | -1.7299E-05 | 1.9795E-07 | 0 |
| 11 | -19.587 | 1.0376E-01 | -3.539E-02 | 4.7116E-03 | -1.5563E-04 | -2.1756E-05 | 1.5309E-06 | 0 |
| 12 | -2.7087 | -1.0562E-02 | -1.6883E-02 | 2.9386E-03 | 2.0213E-04 | -9.0368E-05 | 8.164E-06 | -2.6552E-07 |
| 13 | -2.5192 | -1.5794E-02 | -1.2625E-02 | 4.4585E-03 | -6.9063E-04 | 5.8296E-05 | -2.5878E-06 | 4.5321E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -158.16 | mm | 1.27 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11 | mm | 0.088 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.54 | mm | 0.0283 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.58 | mm | 0.0206 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 277.37 | mm | 2.22 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element6` (calculated 256.204): nearly powerless last element, so its
  printed focal length is very sensitive to rounding; 277.37 vs 256.2.
