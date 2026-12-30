# Phone camera lens, 6 elements, 4.56 mm

- lens: US9389394B2/table-9
- source: US9389394B2
- example: Table 9 (exemplary embodiment 5), in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.55696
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
| 2 | 2.5516 | 0.531 | 1.547 / 56.1 | element 1, asphere |
| 3 | -20.466 | 0.166 | air | asphere |
| 4 | 162.738 | 0.527 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.674 | 0.1 | air | asphere |
| 6 | -3.1599 | 0.3 | 1.620 / 23.4 | element 3, asphere |
| 7 | 8.4243 | 0.69 | air | asphere |
| 8 | -1.5369 | 0.514 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.7191 | 0.1 | air | asphere |
| 10 | 3.3865 | 0.665 | 1.639 / 23.4 | element 5, asphere |
| 11 | 2.9659 | 0.316 | air | asphere |
| 12 | 1.5391 | 0.58 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.307 | 0.28 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 | filter |
| 15 | infinity | 0.696 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.8E-02 | -5E-03 | -4.4E-02 | 3.2E-02 | -2E-02 |
| 3 | 56.736 | -3.5E-02 | -1.5E-02 | -3.2E-02 | 2.1E-02 | -9E-03 |
| 4 | 0 | -2.1E-02 | -4E-03 | -2.6E-02 | 2.5E-02 | -7E-03 |
| 5 | -0.907 | -2.4E-02 | 6E-03 | -1.5E-02 | 1.7E-02 | -7E-03 |
| 6 | 0 | 2.2E-02 | -1.6E-02 | 1.4E-02 | 8E-03 | -5E-03 |
| 7 | 0 | 4.2E-02 | -2E-02 | 1.4E-02 | 0 | 1E-03 |
| 8 | -4.607 | -7.5E-02 | 6.5E-02 | -1.9E-02 | 9E-03 | -1E-03 |
| 9 | -0.817 | -2E-02 | 4.7E-02 | -1.5E-02 | 7E-03 | -1E-03 |
| 10 | -27.087 | -4E-03 | -2E-03 | 0 | 0 | 0 |
| 11 | -43.32 | -1.6E-02 | 0 | 0 | 0 | 0 |
| 12 | -9.15 | -1.02E-01 | 2.8E-02 | -6E-03 | 1E-03 | 0 |
| 13 | -5.584 | -5.8E-02 | 1.4E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.55696 | mm | 0.0182 | printed | lens table of Table 9 (exemplary embodiment 5) in text.md |
| im | paraxial image distance from the last surface |  | 0.696 | mm | 0.0098 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | 4.1856 | mm | 0.01 | printed | text before the table |
| f_element_2 | focal length of element 2 |  | 4.8193 | mm | 0.01 | printed | text before the table |
| f_element_3 | focal length of element 3 |  | -3.67059 | mm | 0.01 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third lens is printed as 1.639. It is read as 1.620, the index of tables 1 and 3:
  only with it do the printed focal length of this lens (-3.67059 mm), the focal length of the whole
  lens and the place of the image follow. With 1.639 the focal length would be 3 % too long. The
  Abbe number is the printed one; tables 1 and 3 have 25.6 with 1.620.
- K is taken as printed (0 is a sphere). With 1 + K, as the program that read tables 1 and 3
  assumed, the picture is less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
