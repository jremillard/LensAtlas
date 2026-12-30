# Phone camera lens, 6 elements, 4.44 mm

- lens: US9389394B2/table-5
- source: US9389394B2
- example: Table 5 (exemplary embodiment 3), in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44431
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Samsung with six plastic lenses. All faces are aspheric; the fourth to sixth
lenses are weak and correct the image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.03 | air |  |
| 2 | 2.778 | 0.583 | 1.547 / 56.1 | element 1, asphere |
| 3 | -11.0039 | 0.131 | air | asphere |
| 4 | -21.0107 | 0.524 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.3483 | 0.1 | air | asphere |
| 6 | -2.5353 | 0.3 | 1.620 / 23.4 | element 3, asphere |
| 7 | 184.8717 | 0.599 | air | asphere |
| 8 | -1.5762 | 0.75 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.8468 | 0.1 | air | asphere |
| 10 | 3.1173 | 0.561 | 1.547 / 56.1 | element 5, asphere |
| 11 | 2.7635 | 0.256 | air | asphere |
| 12 | 1.7873 | 0.717 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.5173 | 0.298 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 | filter |
| 15 | infinity | 0.751 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.7E-02 | -6E-03 | -4.3E-02 | 3.5E-02 | -2.3E-02 |
| 3 | 22.038 | -3.4E-02 | -1.8E-02 | -3.2E-02 | 2.2E-02 | -8E-03 |
| 4 | 62.069 | -1.7E-02 | -5E-03 | -2.6E-02 | 2.6E-02 | 4E-03 |
| 5 | -1.12 | -2.2E-02 | 8E-03 | -1.6E-02 | 1.4E-02 | -5E-03 |
| 6 | 0 | 2.7E-02 | -1.8E-02 | 1.3E-02 | 8E-03 | -4E-03 |
| 7 | 0 | 3.4E-02 | -2.2E-02 | 1.2E-02 | -1E-03 | 1E-03 |
| 8 | -4.23 | -8.1E-02 | 6.2E-02 | -1.9E-02 | 1E-02 | -1E-03 |
| 9 | -0.608 | -2.5E-02 | 4.5E-02 | -1.5E-02 | 7E-03 | -1E-03 |
| 10 | -8.021 | -5E-03 | -1E-03 | 0 | 0 | 0 |
| 11 | -10.397 | -4E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -6.307 | -8.1E-02 | 2.7E-02 | -6E-03 | 1E-03 | 0 |
| 13 | -4.78 | -5.5E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44431 | mm | 0.0178 | printed | lens table of Table 5 (exemplary embodiment 3) in text.md |
| im | paraxial image distance from the last surface |  | 0.751 | mm | 0.0053 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | 4.12028 | mm | 0.01 | printed | text before the table |
| f_element_2 | focal length of element 2 |  | 4.79021 | mm | 0.01 | printed | text before the table |
| f_element_3 | focal length of element 3 |  | -4.03214 | mm | 0.01 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third lens is printed as 1.639. It is read as 1.620, the index of tables 1 and 3:
  only with it do the printed focal length of this lens (-4.03214 mm), the focal length of the whole
  lens and the place of the image follow. With 1.639 the focal length would be 3 % too long. The
  Abbe number is the printed one; tables 1 and 3 have 25.6 with 1.620.
- K is taken as printed (0 is a sphere). With 1 + K, as the program that read tables 1 and 3
  assumed, the picture is less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
