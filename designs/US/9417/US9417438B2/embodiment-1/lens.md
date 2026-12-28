# Wide-angle lens, 5 elements, 1.57 mm, f/2.15

- lens: US9417438B2/embodiment-1
- source: US9417438B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.57
- f_number: 2.15
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.57 mm at f/2.15, with a half field of 48 degrees.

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
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.639 | 0.28 | 1.544 / 55.9 | element 1, asphere |
| 2 | 28.123 | 0.387 | air | asphere |
| 3 | infinity | 0.049 | air | stop |
| 4 | -93.005 | 0.367 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.128 | 0.031 | air | asphere |
| 6 | 2.431 | 0.2 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.757 | 0.093 | air | asphere |
| 8 | -5.015 | 0.763 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.553 | 0.03 | air | asphere |
| 10 | 0.871 | 0.268 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.443 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.418 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 4.007E-01 | -2.4834E-01 | 3.8421E-02 | 8.9958E-01 | -2.0699E+00 | 2.4485E+00 | -1.2505E+00 |
| 2 | -11.374 | 5.319E-01 | 6.3515E-01 | -8.0922E+00 | 3.2418E+01 | -6.0276E+01 | 4.8954E+01 | -1.3666E+01 |
| 4 | -90 | -1.4825E-01 | -2.3425E+00 | 1.2653E+01 | -7.424E+01 | 0 | 0 | 0 |
| 5 | 7.0928 | -2.4101E+00 | 1.2107E+01 | -6.1745E+01 | 1.7456E+02 | -2.2602E+02 | 0 | 0 |
| 6 | 3.9526 | -2.7744E+00 | 9.7773E+00 | -4.3459E+01 | 1.2494E+02 | -1.5898E+02 | 7.0505E+01 | 0 |
| 7 | -15.804 | -2.3568E-01 | -1.6251E+00 | 1.0149E+01 | -3.1663E+01 | 4.6718E+01 | -2.4655E+01 | 0 |
| 8 | 22.153 | 5.5799E-01 | -1.8629E+00 | 7.5642E+00 | -2.1397E+01 | 3.0215E+01 | -1.6109E+01 | 0 |
| 9 | -1.8066 | 3.2051E-01 | -2.6494E+00 | 7.695E+00 | -1.2716E+01 | 1.2469E+01 | -5.0692E+00 | -2.9152E-02 |
| 10 | -9.3891 | 2.3852E-02 | -1.8558E+00 | 4.7931E+00 | -6.6323E+00 | 4.9194E+00 | -1.8116E+00 | 2.608E-01 |
| 11 | -3.5545 | -4.37E-01 | 3.6336E-01 | -1.6404E-01 | -6.7247E-02 | 1.1317E-01 | -4.8003E-02 | 7.0845E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.57 | mm | 0.00628 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -248.32 | mm | 1.99 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.21 | mm | 0.0897 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.87 | mm | 0.015 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
