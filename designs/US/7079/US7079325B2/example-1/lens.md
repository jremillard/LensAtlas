# Camera lens, 8 elements, 1 mm, f/2.6

- lens: US7079325B2/example-1
- source: US7079325B2
- example: Example 1, TABLE-US-00002 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 8 elements and 6
aspheric surfaces. The focal length is 1 mm at f/2.6.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.437 | 0.237 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 1.45 | 0.522 | air | asphere |
| 3 | infinity | 1.494 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.368 | air |  |
| 5 | -2.299 | 0.19 | 1.7545 / 51.57 | element 2 |
| 6 | 2.255 | 0.524 | 1.83649 / 41.22 | element 3 |
| 7 | -2.783 | 3.183 | air |  |
| 8 | infinity | 0.024 | air | stop |
| 9 | 1.66 | 0.324 | 1.522 / 52.2 | element 4, asphere |
| 10 | 28.521 | 0.48 | air | asphere |
| 11 | 11.947 | 0.19 | 1.84937 / 35.51 | element 5 |
| 12 | 1.301 | 0.497 | 1.48749 / 70.44 | element 6 |
| 13 | -2.45 | 0.639 | air |  |
| 14 | -1.705 | 0.19 | 1.84666 / 23.82 | element 7 |
| 15 | -2.363 | 0.024 | air |  |
| 16 | 8.346 | 0.402 | 1.522 / 52.2 | element 8, asphere |
| 17 | -2.413 | 1.837 | air | asphere |
| 18 | infinity | 0.356 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.119 | air |  |
| 20 | infinity | 0.142 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.018E-01 | -5.144E-02 | 2.054E-02 | -3.549E-03 |
| 2 | 0 | 1.096E-01 | -1.567E-03 | -2.116E-02 | 3.252E-02 |
| 9 | 0 | -2.208E-02 | 2.277E-02 | -5.647E-02 | -3.952E-02 |
| 10 | 0 | -1.588E-03 | 3.355E-02 | -9.916E-02 | -4.677E-03 |
| 16 | 0 | -8.225E-03 | -1.018E-03 | 2.186E-03 | 2.652E-02 |
| 17 | 0 | -2.59E-04 | -5.065E-03 | 7.609E-03 | 2.432E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 0.71 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
