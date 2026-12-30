# Phone camera lens, 6 elements, 4.55 mm

- lens: US9389394B2/table-7
- source: US9389394B2
- example: Table 7 (exemplary embodiment 4), in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.54564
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
| 2 | 2.7124 | 0.557 | 1.547 / 56.1 | element 1, asphere |
| 3 | -13.317 | 0.138 | air | asphere |
| 4 | -61.9251 | 0.528 | 1.547 / 56.1 | element 2, asphere |
| 5 | -2.4651 | 0.1 | air | asphere |
| 6 | -2.8255 | 0.3 | 1.620 / 23.4 | element 3, asphere |
| 7 | 17.0342 | 0.592 | air | asphere |
| 8 | -1.5996 | 0.75 | 1.547 / 56.1 | element 4, asphere |
| 9 | -1.8652 | 0.1 | air | asphere |
| 10 | 3.0431 | 0.568 | 1.639 / 23.4 | element 5, asphere |
| 11 | 2.5596 | 0.325 | air | asphere |
| 12 | 1.7117 | 0.689 | 1.547 / 56.1 | element 6, asphere |
| 13 | 1.4679 | 0.275 | air | asphere |
| 14 | infinity | 0.3 | 1.519 / 64.2 | filter |
| 15 | infinity | 0.746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -2.7E-02 | -6E-03 | -4.4E-02 | 3.3E-02 | -2.2E-02 |
| 3 | 16.517 | -3.3E-02 | -1.8E-02 | -3.2E-02 | 2.2E-02 | -8E-03 |
| 4 | 0 | -1.9E-02 | -6E-03 | -2.6E-02 | 2.6E-02 | -5E-03 |
| 5 | -1.058 | -2.3E-02 | 8E-03 | -1.5E-02 | 1.8E-02 | -6E-03 |
| 6 | 0 | 2.6E-02 | -1.7E-02 | 1.3E-02 | 8E-03 | -4E-03 |
| 7 | 0 | 3.5E-02 | -2.2E-02 | 1.3E-02 | 0 | 2E-03 |
| 8 | -4.167 | -7.9E-02 | 6.3E-02 | -1.9E-02 | 1E-02 | -1E-03 |
| 9 | -0.653 | -2.4E-02 | 4.5E-02 | -1.5E-02 | 7E-03 | -1E-03 |
| 10 | -13.297 | 0 | -1E-03 | 0 | 0 | 0 |
| 11 | -15.397 | -4E-03 | -1E-03 | 0 | 0 | 0 |
| 12 | -7.098 | -8.8E-02 | 2.7E-02 | -6E-03 | 1E-03 | 0 |
| 13 | -5.199 | -5.7E-02 | 1.3E-02 | -3E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.54564 | mm | 0.0182 | printed | lens table of Table 7 (exemplary embodiment 4) in text.md |
| im | paraxial image distance from the last surface |  | 0.746 | mm | 0.013 | printed | last thickness |
| f_element_1 | focal length of element 1 |  | 4.17469 | mm | 0.01 | printed | text before the table |
| f_element_2 | focal length of element 2 |  | 4.68306 | mm | 0.01 | printed | text before the table |
| f_element_3 | focal length of element 3 |  | -3.88701 | mm | 0.01 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the third lens is printed as 1.639. It is read as 1.620, the index of tables 1 and 3:
  only with it do the printed focal length of this lens (-3.88701 mm), the focal length of the whole
  lens and the place of the image follow. With 1.639 the focal length would be 3 % too long. The
  Abbe number is the printed one; tables 1 and 3 have 25.6 with 1.620.
- K is taken as printed (0 is a sphere). With 1 + K, as the program that read tables 1 and 3
  assumed, the picture is less sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
