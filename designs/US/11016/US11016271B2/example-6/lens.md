# Miniature camera lens, 7 elements, 4 mm, f/1.58

- lens: US11016271B2/example-6
- source: US11016271B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.58
- half_field_deg: 38.43
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 4 mm at f/1.58, with a half
field of 38.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0068 | 0.3061 | 1.546 / 56.114 | element 1, asphere |
| 2 | 1.7875 | 0.046 | air | asphere |
| 3 | 1.5501 | 0.6732 | 1.546 / 56.114 | element 2, stop, asphere |
| 4 | 26.0899 | 0.046 | air | asphere |
| 5 | 6.578 | 0.2023 | 1.679 / 19.236 | element 3, asphere |
| 6 | 2.6872 | 0.3921 | air | asphere |
| 7 | 43.1399 | 0.287 | 1.646 / 23.528 | element 4, asphere |
| 8 | 16.171 | 0.2406 | air | asphere |
| 9 | 2.0832 | 0.2483 | 1.646 / 23.528 | element 5, asphere |
| 10 | 2.1281 | 0.343 | air | asphere |
| 11 | 7.8332 | 0.5589 | 1.546 / 56.114 | element 6, asphere |
| 12 | -1.8272 | 0.3478 | air | asphere |
| 13 | -4.337 | 0.331 | 1.546 / 56.114 | element 7, asphere |
| 14 | 1.7397 | 0.1457 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.166 |  |
| 16 | infinity | 0.5993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.5715 | 6E-04 | 1.7E-03 | -3.26E-02 | 5.3E-03 | 2.7E-02 | -2.51E-02 | 9.2E-03 |
| 2 | -9.1496 | -6.59E-02 | -8.3E-03 | 2.08E-02 | 3.44E-02 | -5.21E-02 | 2.31E-02 | -3.6E-03 |
| 3 | -2.5622 | -1.13E-01 | 1.695E-01 | -2.165E-01 | 3.458E-01 | -3.334E-01 | 1.719E-01 | -4.15E-02 |
| 4 | -90 | -1.003E-01 | 3.198E-01 | -7.886E-01 | 1.361E+00 | -1.5481E+00 | 1.1116E+00 | -4.533E-01 |
| 5 | 0 | -1.458E-01 | 4.526E-01 | -9.799E-01 | 1.5947E+00 | -1.8113E+00 | 1.3465E+00 | -5.778E-01 |
| 6 | 4.6946 | -9.06E-02 | 2.181E-01 | -3.857E-01 | 4.25E-01 | -2.404E-01 | -4.21E-02 | 1.403E-01 |
| 7 | 0 | -1.25E-01 | 1.857E-01 | -5.941E-01 | 1.161E+00 | -1.5655E+00 | 1.3554E+00 | -7.021E-01 |
| 8 | 0 | -2.053E-01 | 3.083E-01 | -5.902E-01 | 7.259E-01 | -6.22E-01 | 3.607E-01 | -1.355E-01 |
| 9 | -18.27 | -7.25E-02 | -1.04E-02 | 9.31E-02 | -1.203E-01 | 5.74E-02 | -3.1E-03 | -6.8E-03 |
| 10 | -15.127 | -7.76E-02 | -2.2E-02 | 1.069E-01 | -1.279E-01 | 7.99E-02 | -2.84E-02 | 5.4E-03 |
| 11 | 0 | 3.5E-03 | -6.06E-02 | 4.5E-02 | -2.92E-02 | 1.25E-02 | -2.9E-03 | 3E-04 |
| 12 | -1.1693 | 1.574E-01 | -1.53E-01 | 9.62E-02 | -4.15E-02 | 1.26E-02 | -2.5E-03 | 3E-04 |
| 13 | -4.4446 | -1.248E-01 | -2.09E-02 | 6.44E-02 | -3.01E-02 | 7E-03 | -9E-04 | 6E-05 |
| 14 | -8.7431 | -1.165E-01 | 5.2E-02 | -1.61E-02 | 3.5E-03 | -6E-04 | 7E-05 | -4E-06 |

| surface | A18 |
|---|---|
| 1 | -1.3E-03 |
| 2 | 0 |
| 3 | 2.4E-03 |
| 4 | 7.85E-02 |
| 5 | 1.07E-01 |
| 6 | -5.69E-02 |
| 7 | 1.686E-01 |
| 8 | 2.67E-02 |
| 9 | 1.7E-03 |
| 10 | -4E-04 |
| 11 | -2E-05 |
| 12 | -1E-05 |
| 13 | -2E-06 |
| 14 | 1E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -59.064 | mm | 0.473 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.987 | mm | 0.0239 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -40.204 | mm | 0.322 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 48.207 | mm | 0.386 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.768 | mm | 0.0221 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.229 | mm | 0.0178 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.43 deg | 3.25 | mm | 0.065 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image.
- **Doubtful value** `ih` (no ray gets through): printed IMG HT 3.25; no ray reaches this field,
  most likely because the aspheric coefficients are printed with only 4 decimals.
- Index: the patent does not say for which light it is. All 4 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
