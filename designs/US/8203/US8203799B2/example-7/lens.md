# Zoom lens, 8 elements, 5.98 to 17.3 mm, f/3.07 to 5.97

- lens: US8203799B2/example-7
- source: US8203799B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.98 to 17.3
- f_number: 3.07 to 5.97
- half_field_deg: 36.2 to 12.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Lens component, image forming optical system,
and electronic image pickup apparatus using the same". It has 8 elements and 6 aspheric surfaces.
The focal length is 5.98 to 17.3 mm at f/3.07 to 5.97, with a half field of 36.2 to 12.3 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.98015 | 3.0714 | 36.2 | 7.95358 | 0.50682 | 6.0118 |
| 2 | 10.17008 | 4.0188 | 20.4 | 2.65507 | 4.63038 | 5.49708 |
| 3 | 17.29991 | 5.97 | 12.3 | 0.3972 | 13.39461 | 1.50202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.9513 | 0.8 | 1.53071 / 55.69 | element 1, asphere |
| 2 | 9.972 | 0.7 | 1.7629 / 15.8 | element 2, asphere |
| 3 | 20.3506 | 0.8 | 1.53071 / 55.69 | element 3 |
| 4 | 9.2279 | d4 | air | asphere |
| 5 | 2.4445 | 1.2 | 1.7432 / 49.34 | element 4, asphere |
| 6 | 3.4222 | 0.15 | 1.7629 / 15.8 | element 5 |
| 7 | 1.8664 | 0.6 | air | asphere |
| 8 | infinity | 0.2 | air | stop |
| 9 | 6.3242 | 1 | 2.0033 / 28.27 | element 6 |
| 10 | -141.9999 | d10 | air |  |
| 11 | -8.2165 | 1.2 | 1.7432 / 49.34 | element 7 |
| 12 | -5.8953 | d12 | air |  |
| 13 | -8.436 | 0.6 | 1.53071 / 55.69 | element 8, asphere |
| 14 | -6.6299 | 0.3 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 16 | infinity | 0.47867 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -3.2514E-05 | 3.6095E-06 | 0 |
| 2 | 0 | -4.3475E-04 | 1.5498E-05 | 0 |
| 4 | 0 | -1.1455E-03 | 4.2262E-05 | 0 |
| 5 | -2.6186 | 1.5819E-02 | -1.5794E-03 | 9.3004E-05 |
| 7 | 0 | -1.4635E-02 | -1.2864E-03 | -1.585E-03 |
| 13 | 0 | -5.9435E-03 | 3.3217E-04 | -9.3556E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.98015 | mm | 0.0239 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.47867 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.2 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 10.17008 | mm | 0.0407 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.47827 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.4 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 17.29991 | mm | 0.0692 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.46577 | mm | 0.00865 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.3 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
