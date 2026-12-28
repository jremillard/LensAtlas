# Zoom lens, 7 elements, 5.11 to 24.25 mm, f/2.88 to 6.09

- lens: US8873158B2/embodiment-1
- source: US8873158B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 24.25
- f_number: 2.88 to 6.09
- half_field_deg: 37.74 to 9.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 7 elements and 5 aspheric surfaces. The focal length is 5.11 to 24.25 mm at
f/2.88 to 6.09, with a half field of 37.74 to 9.13 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.11 | 2.88 | 37.74 | 15.76 | 4.97 | 3 |
| 2 | 12.76 | 4.88 | 17.23 | 4.17 | 13.45 | 3 |
| 3 | 24.25 | 6.09 | 9.13 | 0.5 | 26.17 | 2.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -70.07 | 1 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.688 | 1.91 | air | asphere |
| 3 | 10.503 | 1.53 | 1.94595 / 18 | element 2 |
| 4 | 20.495 | d4 | air |  |
| 5 | 6.82 | 1.6 | 1.85135 / 40.1 | element 3, asphere |
| 6 | 222.233 | 0.2 | air |  |
| 7 | 8.056 | 1.25 | 1.804 / 46.6 | element 4 |
| 8 | 44.556 | 0.5 | 1.80809 / 22.8 | element 5 |
| 9 | 3.925 | 0.95 | air |  |
| 10 | 317.377 | 1.3 | 1.76802 / 49.2 | element 6, asphere |
| 11 | -18.077 | 0.5 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | 32.356 | 1.5 | 1.713 / 53.9 | element 7 |
| 14 | -30.223 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -38.7519 | 1.00832E-05 | 2.705E-06 | -5.94864E-08 | 2.56058E-10 | 1.734E-12 |
| 2 | -1.39145 | 3.56819E-04 | 7.55304E-06 | -1.4304E-07 | 2.05905E-09 | -4.52444E-11 |
| 5 | -0.227089 | -3.07024E-04 | -6.29064E-06 | 2.04588E-07 | -2.35144E-08 | 0 |
| 10 | 487.266 | 4.43585E-04 | 3.53534E-05 | -7.59402E-06 | 5.32148E-07 | 0 |
| 11 | 0 | 0 | 0 | -6.73754E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.94 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.74 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.76 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.93 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.23 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 24.25 | mm | 0.097 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.93 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.13 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 3.90794): BF is d14 + 0.8/1.51633 + d16 as printed; the
  paraxial focus of the rounded data differs slightly.
