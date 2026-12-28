# Wide-angle lens, 6 elements, 1.15 mm, f/2.25

- lens: US9952410B2/embodiment-8
- source: US9952410B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- f_number: 2.25
- half_field_deg: 94
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.15 mm at f/2.25, with a half field of 94 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.479 | 1.459 | 1.535 / 55.8 | element 1, asphere |
| 2 | 1.889 | 2.383 | air | asphere |
| 3 | -1.683 | 1.03 | 1.544 / 56 | element 2, asphere |
| 4 | -2.312 | 0.613 | air | asphere |
| 5 | infinity | 0.143 | air | stop |
| 6 | 2.363 | 0.629 | 1.535 / 55.8 | element 3, asphere |
| 7 | -1.434 | 0.223 | air | asphere |
| 8 | -2.023 | 0.819 | 1.535 / 55.8 | element 4, asphere |
| 9 | -0.689 | 0.171 | air | asphere |
| 10 | -0.531 | 0.3 | 1.65 / 21.5 | element 5, asphere |
| 11 | -2.701 | 0.092 | air | asphere |
| 12 | -2.874 | 1.105 | 1.544 / 55.9 | element 6, asphere |
| 13 | -0.677 | 0.038 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.9978 | 1.7782E-03 | -3.4955E-04 | 1.8571E-05 | -3.2944E-07 | 0 | 0 |
| 2 | -0.21125 | -3.0299E-02 | 1.3876E-02 | -4.1247E-03 | 4.4219E-04 | 0 | 0 |
| 3 | -0.99027 | 6.265E-02 | -1.2813E-02 | 1.4674E-03 | 2.3509E-04 | 0 | 0 |
| 4 | -1.9875 | 1.0171E-01 | -4.4401E-02 | 2.8656E-02 | 6.3671E-03 | 0 | 0 |
| 6 | -19.902 | 2.513E-01 | -5.57E-01 | 1.4669E+00 | -3.7204E+00 | 3.1105E+00 | 0 |
| 7 | -4.4815 | 6.5987E-02 | -6.8587E-01 | 1.4733E+00 | -2.8585E+00 | 1.7176E+00 | 0 |
| 8 | -5.5971 | 1.6919E-01 | -5.8775E-01 | 7.4011E-02 | -1.7289E-01 | 0 | 0 |
| 9 | -1.6813 | 4.3388E-01 | -5.579E-01 | -2.4696E-01 | 8.5868E-01 | -4.9276E-01 | 0 |
| 10 | -1.1812 | 5.0906E-01 | -5.5101E-01 | 5.3649E-01 | -2.9338E-01 | 0 | 0 |
| 11 | -0.70588 | -1.8408E-01 | 5.3474E-01 | -3.2268E-01 | 4.2221E-02 | 1.1245E-02 | 0 |
| 12 | 1.1425 | 1.417E-01 | 1.1366E-01 | -1.2043E-01 | 4.4793E-02 | -5.6224E-03 | -1.9545E-04 |
| 13 | -1.86 | 1.7836E-01 | 4.395E-02 | -1.6082E-01 | 1.2146E-01 | -3.6309E-02 | 3.6504E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.28 | mm | 0.0502 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.94 | mm | 0.216 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.61 | mm | 0.0129 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.07 | mm | 0.00856 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
