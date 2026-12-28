# Camera lens, 8 elements, 1 mm, f/2.6

- lens: US7079325B2/example-2
- source: US7079325B2
- example: Example 2, TABLE-US-00006 in text.md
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
| 1 | 55.024 | 0.275 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 1.575 | 0.649 | air | asphere |
| 3 | infinity | 1.788 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.328 | air |  |
| 5 | -2.581 | 0.22 | 1.7545 / 51.57 | element 2 |
| 6 | 2.179 | 0.515 | 1.8266 / 41.7 | element 3 |
| 7 | -3.195 | 3.543 | air |  |
| 8 | infinity | 0.028 | air | stop |
| 9 | 1.691 | 0.346 | 1.59823 / 36.07 | element 4 |
| 10 | 8.006 | 0.464 | air |  |
| 11 | -6.017 | 0.22 | 1.84666 / 23.82 | element 5 |
| 12 | 2.628 | 0.028 | air |  |
| 13 | 2.638 | 0.585 | 1.522 / 52.2 | element 6, asphere |
| 14 | -2.06 | 0.731 | air | asphere |
| 15 | -2.445 | 0.22 | 1.84666 / 23.82 | element 7 |
| 16 | -3.708 | 0.028 | air |  |
| 17 | 5.452 | 0.435 | 1.522 / 52.2 | element 8, asphere |
| 18 | -3.339 | 1.912 | air | asphere |
| 19 | infinity | 0.413 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.138 | air |  |
| 21 | infinity | 0.165 | 1.5168 / 64.2 |  |
| 22 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.093E-01 | -5.021E-02 | 1.349E-02 | -1.618E-03 |
| 2 | 0 | 1.206E-01 | -1.066E-03 | -1.712E-02 | 5.968E-03 |
| 13 | 0 | -5.518E-02 | -2.038E-03 | -6.326E-03 | 0 |
| 14 | 0 | 1.009E-03 | 3.363E-03 | -9.061E-03 | 0 |
| 17 | 0 | -1.929E-02 | 2.799E-02 | -4.509E-02 | 0 |
| 18 | 0 | -1.612E-02 | 2.6E-02 | -3.984E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 0.77 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
