# Wide-angle lens, 7 elements, 1.99 mm, f/2

- lens: US12276777B2/embodiment-2
- source: US12276777B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2
- half_field_deg: 92.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Photographing module". It has 7 elements and 10 aspheric
surfaces. The focal length is 1.99 mm at f/2, with a half field of 92.5 degrees.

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
- Half field: 92.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.369 | 0.521 | 1.804 / 46.5 | element 1 |
| 2 | 2.396 | 1.594 | air |  |
| 3 | 3.344 | 0.52 | 1.544 / 56 | element 2, asphere |
| 4 | 1.297 | 0.849 | air | asphere |
| 5 | 4.886 | 1.311 | 1.904 / 31.3 | element 3 |
| 6 | -9.199 | 0.568 | air |  |
| 7 | infinity | 0.137 | air | stop |
| 8 | 5.789 | 1.106 | 1.544 / 56 | element 4, asphere |
| 9 | -2.731 | 0.218 | air | asphere |
| 10 | -13.754 | 0.466 | 1.671 / 19.2 | element 5, asphere |
| 11 | 2.183 | 0.174 | air | asphere |
| 12 | 3.586 | 1.436 | 1.544 / 56 | element 6, asphere |
| 13 | -9.328 | 1.096 | air | asphere |
| 14 | 2.051 | 1.108 | 1.544 / 56 | element 7, asphere |
| 15 | 3.873 | 0.6 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.671 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -11.699 | -3.1466E-02 | 5.7005E-03 | 1.7139E-04 | -2.962E-04 | 3.7515E-05 | 3.1431E-06 | -6.4629E-07 |
| 4 | -1.8487 | -1.8878E-02 | 1.7675E-02 | -5.7612E-03 | 2.0257E-03 | -3.2734E-04 | -5.9497E-05 | 3.4124E-05 |
| 8 | -9.5121 | 2.1938E-02 | -8.104E-03 | 1.4851E-02 | -4.4863E-03 | -1.5117E-02 | 1.478E-02 | -4.4367E-03 |
| 9 | -2.256 | -2.8321E-02 | -5.5307E-03 | 3.4635E-02 | -2.989E-02 | 4.4789E-03 | 2.5187E-03 | -8.6364E-04 |
| 10 | 88.179 | -1.4719E-01 | 4.7406E-02 | 1.0986E-02 | -2.2098E-02 | 9.2066E-03 | -5.261E-03 | 1.6473E-03 |
| 11 | -5.1296 | -6.8333E-02 | 3.2423E-02 | -6.2993E-03 | -6.1683E-04 | 2.821E-04 | 2.764E-05 | -1.065E-05 |
| 12 | -2.5599 | -7.0005E-03 | -1.1421E-02 | 6.9282E-03 | -1.7145E-03 | 5.7727E-05 | 4.7319E-05 | -6.2306E-06 |
| 13 | 1.8211 | -4.9345E-02 | 2.0477E-02 | -7.0081E-03 | 1.25E-03 | -2.4459E-05 | -2.917E-05 | 3.579E-06 |
| 14 | -3.5454 | -2.4399E-03 | -5.9364E-04 | 1.2636E-04 | -3.0634E-05 | 9.3894E-07 | 4.2834E-07 | -3.1561E-08 |
| 15 | -0.2528 | -2.0391E-02 | 1.805E-03 | -1.5381E-04 | -4.5386E-06 | 1.4706E-06 | -1.4107E-08 | -5.0126E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.97 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.26 | mm | 0.0341 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.75 | mm | 0.022 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.57 | mm | 0.0526 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element5` (calculated -2.77513): about 0.9% low for the printed index
  1.671/19.2; consistent with focal lengths computed at a longer-than-listed reference (near 546-555
  nm).
