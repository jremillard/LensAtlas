# Camera lens, 3 elements, 5.14 mm, f/2.8

- lens: US6987625B2/example-2
- source: US6987625B2
- example: Example 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.8
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 3 elements and 6
aspheric surfaces. The focal length is 5.14 mm at f/2.8, with a half field of 30.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.508 | 1.07 | 1.525 / 56 | stop, asphere |
| 2 | 2.893 | 0.67 | air | asphere |
| 3 | -3.569 | 1.05 | 1.525 / 56 | element 2, asphere |
| 4 | -1.66 | 0.2 | air | asphere |
| 5 | -4.09 | 0.7 | 1.585 / 30 | element 3, asphere |
| 6 | 8.372 | 1 | air | asphere |
| 7 | infinity | 0.5 | 1.517 / 64 | plate |
| 8 | infinity | 0.6020894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.1462 | 7.3620846E-02 | 1.8628327E-02 | 0 | 0 |
| 2 | -0.0551 | 5.0785078E-02 | -6.4743745E-03 | 8.1375425E-02 | 0 |
| 3 | 0 | -4.1673942E-02 | 0 | 0 | 0 |
| 4 | -1.4748 | 2.5706647E-03 | 1.0262213E-02 | 0 | 0 |
| 5 | 0 | -2.1213273E-02 | 1.7673811E-03 | 0 | 0 |
| 6 | 0 | -4.7189863E-02 | 5.4889783E-03 | -9.8844356E-04 | 4.1160933E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
