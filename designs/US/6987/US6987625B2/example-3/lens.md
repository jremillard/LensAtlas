# Camera lens, 3 elements, 6.12 mm, f/2.8

- lens: US6987625B2/example-3
- source: US6987625B2
- example: Example 3 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.12
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Enplas Corporation from the patent "Imaging lens system". It has 3 elements and 6
aspheric surfaces. The focal length is 6.12 mm at f/2.8, with a half field of 31 degrees.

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
- Half field: 31 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.898 | 1.25 | 1.525 / 56 | stop, asphere |
| 2 | 4.753 | 0.63 | air | asphere |
| 3 | -3.544 | 1.77 | 1.525 / 56 | element 2, asphere |
| 4 | -1.666 | 0.59 | air | asphere |
| 5 | -1.932 | 0.76 | 1.585 / 28 | element 3, asphere |
| 6 | -12.54 | 0.9 | air | asphere |
| 7 | infinity | 0.5 | 1.517 / 64 | plate |
| 8 | infinity | 0.6997583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -0.9857 | 2.014431E-02 | 9.0746559E-03 |
| 2 | 6.7169 | 9.7180732E-03 | 8.2112836E-03 |
| 3 | 8.0272 | -1.7627963E-02 | 6.2161439E-03 |
| 4 | -2.296 | -3.125705E-02 | 2.3536937E-03 |
| 5 | -0.6326 | -1.7943021E-03 | -3.9646608E-03 |
| 6 | 0 | -1.5153272E-02 | -1.8413849E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.12 | mm | 0.0245 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
