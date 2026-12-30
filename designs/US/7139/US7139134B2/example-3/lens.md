# Camera lens, 2 elements, 3 mm, f/2.8

- lens: US7139134B2/example-3
- source: US7139134B2
- example: Example 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 2 elements and 4
aspheric surfaces. The focal length is 3 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.418 | 1.15 | 1.54 / 56 | element 1, asphere |
| 2 | 2.381 | 0.05 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | infinity | 0.2 | air |  |
| 5 | -4.878 | 1.15 | 1.54 / 56 | element 2, asphere |
| 6 | -1.575 | 0 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64 | plate |
| 8 | infinity | 1.1544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 8.06E-03 | -2.65E-03 | 1.51E-02 | 0 |
| 2 | 1.7 | 3.19E-02 | -1.47E-02 | 0 | 0 |
| 5 | 0 | -1.26E-01 | -1.72E-01 | -4.59E-01 | 0 |
| 6 | 0.716 | 2.22E-02 | -3.37E-02 | 3.33E-02 | -1.9E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.1544 | mm | 0.03 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index is printed with two decimals only, 1.54; with 1.5425 the printed focal length and image
  distance would fit exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
