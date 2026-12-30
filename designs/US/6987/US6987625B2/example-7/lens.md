# Camera lens, 3 elements, 5.14 mm, f/2.8

- lens: US6987625B2/example-7
- source: US6987625B2
- example: Example 7 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.8
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 3 elements and 6
aspheric surfaces. The focal length is 5.14 mm at f/2.8, with a half field of 30.9 degrees.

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
- Half field: 30.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.648 | 1.1 | 1.589 / 61 | stop, asphere |
| 2 | 2.609 | 0.67 | air | asphere |
| 3 | -4.722 | 1.1 | 1.525 / 56 | element 2, asphere |
| 4 | -1.692 | 0.23 | air | asphere |
| 5 | -3.555 | 0.71 | 1.585 / 30 | element 3, asphere |
| 6 | 17.433 | 1 | air | asphere |
| 7 | infinity | 0.5 | 1.517 / 64 | plate |
| 8 | infinity | 0.6382631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.5332 | 6.8829044E-02 | 9.0912474E-03 | 0 | 0 |
| 2 | 0.2134 | 4.9451715E-02 | -4.898075E-03 | 4.4673608E-02 | 0 |
| 3 | 0 | -4.145803E-02 | 0 | 0 | 0 |
| 4 | -1.9999 | -1.3626111E-02 | 1.1434664E-02 | 0 | 0 |
| 5 | 0 | -1.2213748E-02 | 1.4568518E-03 | 0 | 0 |
| 6 | 0 | -2.2967717E-02 | -1.6858693E-03 | 5.3348708E-04 | -8.8036611E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
