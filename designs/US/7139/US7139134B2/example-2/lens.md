# Camera lens, 2 elements, 3.09 mm, f/2.8

- lens: US7139134B2/example-2
- source: US7139134B2
- example: Example 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.09
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Image pickup lens". It has 2 elements and 4
aspheric surfaces. The focal length is 3.09 mm at f/2.8.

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
| 1 | 1.405 | 1.1 | 1.525 / 56 | element 1, asphere |
| 2 | 1.667 | 0.05 | air | asphere |
| 3 | infinity | 0.25 | air | stop |
| 4 | -20 | 1.1 | 1.525 / 56 | element 2, asphere |
| 5 | -1.58 | 0 | air | asphere |
| 6 | infinity | 0.9 | 1.516 / 64 | plate |
| 7 | infinity | 1.2489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.91E-03 | 2.17E-02 | -2.32E-02 | 1.88E-02 |
| 2 | 6.61 | -8.36E-02 | -3.57E-01 | 0 | 0 |
| 4 | 0 | -9.21E-02 | -2.82E-02 | -2.25E-01 | 0 |
| 5 | 0.912 | 5.96E-03 | -1.69E-02 | 1.88E-02 | -1.57E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.09 | mm | 0.0124 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1.2489 | mm | 0.03 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the two lenses is printed 1.52, with two decimals only. With 1.525 both the printed
  focal length and the printed image distance fit exactly in examples 1, 2, 4 and 5 (with 1.52 they
  are 0.7 and 1.6 to 2 percent too long), so 1.525 is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
