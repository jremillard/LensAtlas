# Camera lens, 2 elements, 4.01 mm, f/2.8

- lens: US6992841B2/example-8
- source: US6992841B2
- example: Example 8 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.8
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 4.01 mm at f/2.8, with a half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.124 | 1.1 | 1.525 / 56 | element 1, asphere |
| 2 | 1.905 | 0.1 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | infinity | 0.15 | air |  |
| 5 | -3.636 | 1.25 | 1.525 / 56 | element 2, asphere |
| 6 | -4.545 | 0 | air | asphere |
| 7 | infinity | 0.5 | 1.516 / 64.1 | plate |
| 8 | infinity | 1.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -8.3E-03 | 1.7E-02 | -2.6E-02 | 1.6E-02 |
| 2 | -17 | 3.5E-01 | -2.3E-01 | 0 | 0 |
| 5 | 0 | -2.3E-01 | 1.1E-01 | -1.1E+00 | 0 |
| 6 | 9.8 | -3E-02 | -2.4E-02 | 1.8E-02 | -9.3E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 1.198 | mm | 0.03 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
