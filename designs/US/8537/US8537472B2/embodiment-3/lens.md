# Miniature camera lens, 5 elements, 4.25 mm, f/2.6

- lens: US8537472B2/embodiment-3
- source: US8537472B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.25
- f_number: 2.6
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.25 mm at f/2.6, with a
half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3055 | 0.426 | 1.544 / 55.9 | element 1, asphere |
| 2 | 237.7168 | 0.113 | air | asphere |
| 3 | infinity | 1.02 | air | stop |
| 4 | -3238.6956 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.5164 | 0.081 | air | asphere |
| 6 | 1.93257 | 0.588 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.5274 | 0.4 | air | asphere |
| 8 | -4.2713 | 1.064 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.00267 | 0.07 | air | asphere |
| 10 | 9.6194 | 0.877 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.05845 | 0.8 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.354 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.49458 | -3.73796E-02 | -1.49164E-02 | -1.50877E-02 | 5.05363E-03 | -8.14872E-03 | 1.27466E-03 |
| 2 | -1 | -2.37124E-02 | -2.18882E-02 | 2.90431E-03 | 1.58654E-02 | -5.00459E-02 | 3.07758E-02 |
| 4 | -1 | 1.32076E-02 | -5.06113E-02 | -1.6149E-02 | 4.2071E-02 | -2.80265E-02 | 5.95734E-03 |
| 5 | -9.39308 | -2.98142E-03 | -2.461E-02 | 1.27953E-02 | -9.10444E-03 | 2.65229E-03 | -2.00716E-04 |
| 6 | -4.96512 | -2.90143E-02 | -5.2231E-03 | 1.78209E-02 | -1.28825E-02 | 3.07166E-03 | -1.90188E-04 |
| 7 | -0.0672872 | -2.60367E-02 | -2.22665E-02 | 1.29421E-02 | -3.42704E-03 | 1.40624E-04 | 0 |
| 8 | 4.60812 | 2.1736E-02 | 1.07287E-02 | -2.06522E-02 | 1.47884E-02 | -4.22066E-03 | 4.59782E-04 |
| 9 | -3.15531 | -6.46329E-02 | 2.63001E-02 | -1.06903E-02 | 3.62397E-03 | -3.49827E-04 | 1.40701E-05 |
| 10 | -1 | -2.5951E-02 | -8.20031E-03 | 4.79819E-03 | -7.45511E-04 | -1.55784E-04 | 3.60703E-05 |
| 11 | -5.29573 | -3.16082E-02 | 7.31632E-03 | -1.46459E-03 | 1.32358E-04 | -5.33084E-06 | -4.93104E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.25 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.16 | mm | 0.0493 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.95 | mm | 0.0556 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
