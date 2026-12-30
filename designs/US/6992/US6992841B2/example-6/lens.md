# Camera lens, 2 elements, 4.54 mm, f/2.8

- lens: US6992841B2/example-6
- source: US6992841B2
- example: Example 6 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54
- f_number: 2.8
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 2 elements and 4
aspheric surfaces. The focal length is 4.54 mm at f/2.8, with a half field of 27.5 degrees.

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
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.333 | 1.2 | 1.525 / 56 | element 1, asphere |
| 2 | 2.2 | 0.1 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | infinity | 0.35 | air |  |
| 5 | -4.4 | 1.1 | 1.525 / 56 | element 2, asphere |
| 6 | -4 | 0 | air | asphere |
| 7 | infinity | 0.3 | 1.516 / 64.1 | plate |
| 8 | infinity | 1.778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.6E-03 | -7.79E-05 | 5.5E-03 | -7E-03 |
| 2 | -10 | 1.3E-01 | -7.3E-02 | 0 | 0 |
| 5 | 0 | -2.1E-01 | 2.1E-01 | -7.5E-01 | 0 |
| 6 | 4.6 | -5.4E-02 | -1E-02 | 1.5E-02 | -1.3E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54 | mm | 0.0182 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 1.778 | mm | 0.03 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 6 is printed 4.6E without an exponent; it is taken as 4.6.
- The table was read by an AI from the text of the patent and traced before it was taken.
