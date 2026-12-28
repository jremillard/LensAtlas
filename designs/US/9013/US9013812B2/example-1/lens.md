# Wide-angle lens, 5 elements, 1.69 mm, f/2.1

- lens: US9013812B2/example-1
- source: US9013812B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.69
- f_number: 2.1
- half_field_deg: 83.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 5 elements and 4
aspheric surfaces. The focal length is 1.69 mm at f/2.1, with a half field of 83.8 degrees.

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
- Half field: 83.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.625 | 0.55 | 1.8042 / 46.5 | element 1 |
| 2 | 2 | 1.371 | air |  |
| 3 | -4.201 | 0.745 | 1.5312 / 56 | element 2, asphere |
| 4 | 74.434 | 0.991 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.198 | 2.698 | 1.5312 / 56 | element 3, asphere |
| 7 | -2.532 | 0.507 | air | asphere |
| 8 | 4.706 | 2.021 | 1.7725 / 49.6 | element 4 |
| 9 | -2.281 | 0.5 | 1.9229 / 20.9 | element 5 |
| 10 | 28.29 | 0.3 | air |  |
| 11 | infinity | 0.5 | 1.5163 / 64.1 |  |
| 12 | infinity | 1.476 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.1751 | 6.768E-02 | -1.157E-02 | 3.337E-04 | 2.697E-04 | 2.538E-04 | -1.105E-04 | 1.049E-05 |
| 4 | 0 | 9.8E-02 | -2.548E-02 | 7.4E-02 | -9.734E-02 | 4.625E-02 | 8.352E-03 | -7.932E-03 |
| 6 | 0 | 4.279E-03 | 1.224E-02 | -1.018E-02 | 2.64E-03 | 0 | 0 | 0 |
| 7 | 0 | 8.042E-03 | 6.357E-03 | -2.012E-03 | 6.52E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.69 | mm | 0.00676 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.15 | mm | 0.0252 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.46 | mm | 0.0597 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
