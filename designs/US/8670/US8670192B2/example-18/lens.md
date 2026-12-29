# Camera lens, 5 elements, 4.8 mm

- lens: US8670192B2/example-18
- source: US8670192B2
- example: Example 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 1.8
- half_field_deg: 28.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.8 mm.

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
- Half field: 28.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.4407 | 1.196 | 1.48749 / 70.2 | element 1 |
| 2 | 3.276 | 1.9991 | air |  |
| 3 | 5.7789 | 3.486 | 1.755 / 52.3 | element 2 |
| 4 | -7.6982 | 0.0844 | air |  |
| 5 | infinity | 1.7836 | air | stop |
| 6 | -4.3468 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 5.8513 | 0.15 | air | asphere |
| 8 | 5.7096 | 1.8566 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.8467 | 0.2 | air | asphere |
| 10 | 4.8518 | 1.4002 | 1.53389 / 56 | element 5, asphere |
| 11 | 317.78 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.8208 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 1.6844785E-04 | -7.585332E-04 | -6.6426729E-04 | -1.3533735E-04 | 4.3079874E-05 | 4.1654509E-05 | -3.3789136E-05 |
| 7 | -1 | 7.0185338E-04 | -9.0933989E-04 | 1.0256076E-04 | 1.8259186E-04 | -5.55112E-05 | -1.8194937E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.0649616E-04 | 3.6065443E-03 | 3.1934651E-05 | -2.7835748E-05 | -3.1609953E-06 | 7.7356887E-06 | -1.5324902E-05 |
| 9 | -6.247 | -3.2246333E-03 | -1.1898333E-03 | -9.3408724E-05 | 2.2570536E-04 | -1.9686644E-05 | 5.4148567E-05 | 0 |
| 10 | -1 | -2.119781E-03 | 3.0189441E-04 | 6.4734432E-05 | 9.5909049E-06 | -9.249499E-06 | 4.4304458E-07 | 0 |
| 11 | -1 | 1.0659509E-03 | 8.2790745E-05 | 8.2858011E-05 | -5.8983724E-05 | -4.7543481E-05 | 1.366593E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -7.2526843E-06 |
| 7 | -1.4400348E-05 |
| 8 | 3.8865615E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
