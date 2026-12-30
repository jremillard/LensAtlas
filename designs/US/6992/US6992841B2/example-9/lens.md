# Camera lens, 2 elements, 2.39 mm, f/2.8

- lens: US6992841B2/example-9
- source: US6992841B2
- example: Example 9 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.39
- f_number: 2.8
- half_field_deg: 29
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 2.39 mm at f/2.8, with a half field of 29 degrees.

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
- Half field: 29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.952 | 0.7 | 1.525 / 56 | element 1, asphere |
| 2 | 1.818 | 0.05 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | infinity | 0.1 | air |  |
| 5 | -5 | 0.7 | 1.525 / 56 | element 2, asphere |
| 6 | -1.818 | 0 | air | asphere |
| 7 | infinity | 0.7 | 1.516 / 64.1 | plate |
| 8 | infinity | 0.788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.5E-02 | 1.5E-01 | -5.5E-01 | 2E-01 |
| 2 | 0 | -1.8E-01 | -7E-01 | 0 | 0 |
| 5 | 0 | -6E-01 | -8.1E-01 | -1E+01 | 0 |
| 6 | 3.1 | -3E-02 | -4.4E-01 | 7.9E-01 | -1.2E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.39 | mm | 0.00956 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.788 | mm | 0.03 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
