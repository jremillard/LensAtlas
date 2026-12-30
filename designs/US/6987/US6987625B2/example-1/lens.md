# Camera lens, 3 elements, 5.14 mm, f/2.8

- lens: US6987625B2/example-1
- source: US6987625B2
- example: Example 1 in text.md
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
| 1 | 1.633 | 1.1 | 1.525 / 56 | stop, asphere |
| 2 | 3.179 | 0.66 | air | asphere |
| 3 | -4.2 | 1.1 | 1.525 / 56 | element 2, asphere |
| 4 | -1.537 | 0.2 | air | asphere |
| 5 | -4.059 | 0.7 | 1.585 / 30 | element 3, asphere |
| 6 | 5.947 | 1 | air | asphere |
| 7 | infinity | 0.5 | 1.517 / 64 | plate |
| 8 | infinity | 0.6869862 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.5097 | 7.2970845E-02 | 7.626011E-03 | 0 | 0 |
| 2 | 0.9109 | 5.8065758E-02 | -1.5618288E-02 | 4.722669E-02 | 0 |
| 3 | 0 | -2.2531811E-02 | 0 | 0 | 0 |
| 4 | -0.892 | -1.3135149E-02 | 1.1132169E-02 | 0 | 0 |
| 5 | 0 | -8.5129015E-02 | 1.2008824E-02 | 0 | 0 |
| 6 | 0 | -7.3321707E-02 | 1.1080802E-02 | -1.2612973E-03 | 4.6066465E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
