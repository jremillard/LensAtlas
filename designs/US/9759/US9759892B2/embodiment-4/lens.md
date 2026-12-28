# Wide-angle lens, 5 elements, 3.35 mm, f/2.3

- lens: US9759892B2/embodiment-4
- source: US9759892B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.3
- half_field_deg: 58
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.35 mm at f/2.3, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.549 | 0.895 | 1.544 / 56 | element 1, asphere |
| 2 | 2.31 | 1.779 | air | asphere |
| 3 | -26.143 | 2.436 | 1.584 / 28.2 | element 2, asphere |
| 4 | -9.647 | 0.816 | air | asphere |
| 5 | -7.386 | 0.798 | 1.544 / 56 | element 3, asphere |
| 6 | -6.287 | -0.123 | air | asphere |
| 7 | infinity | 0.722 | air | stop |
| 8 | 3.248 | 4.274 | 1.544 / 56 | element 4, asphere |
| 9 | -2.282 | 0.128 | air | asphere |
| 10 | -1.756 | 0.505 | 1.66 / 20.4 | element 5, asphere |
| 11 | -3.982 | 1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 1.969 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -1 | 3.0929E-03 | -4.054E-04 | 1.9478E-05 | -3.4127E-07 | -1.8707E-11 |
| 2 | -0.73229 | 1.352E-02 | 4.7611E-04 | 4.2899E-04 | -5.6233E-05 | 4.342E-18 |
| 3 | -99 | 5.0926E-03 | 7.4164E-04 | -1.7611E-04 | -1.4492E-05 | 0 |
| 4 | -99 | 1.5119E-02 | 5.5886E-03 | -1.672E-03 | 1.2146E-04 | 0 |
| 5 | -44.13 | 3.216E-02 | -2.5613E-03 | -1.5003E-04 | 8.1511E-05 | 0 |
| 6 | 1.93 | -2.1314E-03 | 9.2143E-04 | -3.2448E-04 | 9.6002E-05 | 0 |
| 8 | -4.4636 | -3.5187E-03 | 5.8248E-04 | -1.4012E-04 | -9.3724E-06 | 0 |
| 9 | -0.83417 | 1.9718E-03 | 9.0408E-04 | -2.6245E-04 | 2.6079E-05 | 0 |
| 10 | -0.68637 | 2.8361E-02 | -2.0986E-03 | 1.4298E-05 | 2.9642E-05 | 0 |
| 11 | -1 | 1.9935E-02 | -2.3727E-03 | 1.6118E-04 | -3.8538E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.46 | mm | 0.0357 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.81 | mm | 0.198 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.81 | mm | 0.494 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A12 row are lost; −1.8707E−11 is read as surface 1 as in embodiments 1 and
  2. The column of the second value is uncertain (taken as surface 2); its effect is negligible on
  any surface.
