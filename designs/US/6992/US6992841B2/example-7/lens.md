# Camera lens, 2 elements, 3.97 mm, f/2.8

- lens: US6992841B2/example-7
- source: US6992841B2
- example: Example 7 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 3.97 mm at f/2.8, with a half field of 30 degrees.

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
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.143 | 1.1 | 1.525 / 56 | element 1, asphere |
| 2 | 1.905 | 0.1 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | infinity | 0.15 | air |  |
| 5 | -3.704 | 1.1 | 1.525 / 56 | element 2, asphere |
| 6 | -3.922 | 0 | air | asphere |
| 7 | infinity | 0.5 | 1.516 / 64.1 | plate |
| 8 | infinity | 1.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.7E-03 | 1.8E-02 | -2.8E-02 | 1.8E-02 |
| 2 | 0 | 8.3E-02 | -1.6E-01 | 4.4E-01 | 0 |
| 5 | 0 | -2.2E-01 | 2.9E-02 | -9.5E-01 | 0 |
| 6 | 8.08 | -2.3E-02 | -2.7E-02 | 1.7E-02 | -1E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | Example 7 in text.md |
| bf | paraxial focus from the last surface |  | 1.327 | mm | 0.03 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
