# Camera lens, 7 elements, 1 mm, f/2.45

- lens: US7079325B2/example-3
- source: US7079325B2
- example: Example 3, TABLE-US-00010 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Co., Ltd. from the patent "Taking lens apparatus". It has 7 elements and 6
aspheric surfaces. The focal length is 1 mm at f/2.45.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.258 | 0.205 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 2.251 | 0.346 | air | asphere |
| 3 | infinity | 1.33 | 1.84666 / 23.82 |  |
| 4 | infinity | 0.216 | air |  |
| 5 | -1.601 | 0.377 | 1.85 / 40.04 | element 2 |
| 6 | 225.358 | 0.087 | air |  |
| 7 | 11.123 | 0.296 | 1.62004 / 39.29 | element 3 |
| 8 | -1.694 | 2.818 | air |  |
| 9 | infinity | 0.282 | air | stop |
| 10 | 1.211 | 0.797 | 1.717 / 47.86 | element 4 |
| 11 | -5.506 | 0.02 | air |  |
| 12 | -19.16 | 0.164 | 1.84666 / 23.82 | element 5, asphere |
| 13 | 1.723 | 0.461 | air | asphere |
| 14 | -1.526 | 0.164 | 1.84666 / 23.82 | element 6 |
| 15 | -2.471 | 0.02 | air |  |
| 16 | 4.471 | 0.327 | 1.522 / 52.2 | element 7, asphere |
| 17 | -1.859 | 1.455 | air | asphere |
| 18 | infinity | 0.307 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.102 | air |  |
| 20 | infinity | 0.123 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.983E-01 | -4.046E-01 | 2.663E-01 | -6.991E-02 |
| 2 | 0 | 4.586E-01 | -1.878E-01 | -1.218E-01 | 3.315E-01 |
| 12 | 0 | 9.413E-02 | -2.306E-01 | 1.616E-01 | -7.092E-02 |
| 13 | 0 | 2.761E-01 | -5.356E-03 | -4.808E-03 | 5.954E-01 |
| 16 | 0 | -1.678E-02 | 2.537E-02 | -1.248E-01 | 5.898E-02 |
| 17 | 0 | 9.025E-03 | 1.056E-02 | -7.479E-02 | 1.432E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Image height 0.57 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
