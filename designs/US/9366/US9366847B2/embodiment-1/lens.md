# Miniature camera lens, 7 elements, 5.3 mm, f/2.1

- lens: US9366847B2/embodiment-1
- source: US9366847B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.3
- f_number: 2.1
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.3 mm at f/2.1, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.308 | air | stop |
| 2 | 2.654 | 0.452 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.716 | 0.059 | air | asphere |
| 4 | 3.744 | 0.625 | 1.544 / 55.9 | element 2, asphere |
| 5 | 96.858 | 0.069 | air | asphere |
| 6 | 2.738 | 0.26 | 1.633 / 23.4 | element 3, asphere |
| 7 | 1.846 | 0.722 | air | asphere |
| 8 | infinity | 0.963 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.633 | 0.078 | air | asphere |
| 10 | -1.256 | 0.614 | 1.633 / 23.4 | element 5, asphere |
| 11 | -1.547 | 0.062 | air | asphere |
| 12 | -3.216 | 0.4 | 1.633 / 23.4 | element 6, asphere |
| 13 | -4.433 | 1.121 | air | asphere |
| 14 | 27.704 | 0.35 | 1.535 / 55.7 | element 7, asphere |
| 15 | 2.151 | 0.6 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5617 | 1.4436E-02 | 5.6396E-03 | -5.7355E-03 | 1.8196E-03 | 9.7976E-04 | -4.8334E-04 | 6.0586E-05 |
| 3 | -20 | -1.1067E-02 | 8.014E-03 | -3.9058E-03 | 4.4662E-03 | 8.0133E-04 | -4.1346E-04 | -9.3249E-05 |
| 4 | -2.8093 | -3.725E-02 | 2.9977E-02 | -2.0926E-02 | 1.2453E-02 | -4.8342E-04 | -1.47E-03 | 2.0429E-04 |
| 5 | -1 | 5.5248E-03 | -6.55E-03 | 1.6038E-03 | -6.8835E-03 | 6.1358E-03 | -2.2356E-03 | 2.2791E-04 |
| 6 | -1.0472 | -8.0256E-02 | 3.1166E-02 | -2.7591E-02 | 1.5033E-02 | -5.0952E-03 | 1.1335E-03 | -1.2196E-04 |
| 7 | -1.7034 | -6.4892E-02 | 3.3539E-02 | -1.5958E-02 | 5.2506E-03 | -6.3505E-04 | -4.8209E-05 | 2.3866E-05 |
| 8 | -1 | -1.5344E-02 | -1.4815E-02 | 1.6363E-02 | -1.2418E-02 | 6.1466E-03 | -1.7585E-03 | 2.0236E-04 |
| 9 | -4.5573 | -4.0939E-03 | -3.5512E-02 | 2.7556E-02 | -1.2172E-02 | 3.3438E-03 | -5.2931E-04 | 4.0681E-05 |
| 10 | -1.9931 | 1.1503E-01 | -8.2179E-02 | 4.2696E-02 | -1.5553E-02 | 3.4548E-03 | -3.7288E-04 | 1.1639E-05 |
| 11 | -2.3831 | 7.5666E-02 | -3.1274E-02 | 1.07E-02 | -4.1447E-03 | 8.1224E-04 | -6.0865E-05 | 8.6034E-07 |
| 12 | -20 | -2.5444E-02 | 5.9287E-03 | 2.4093E-03 | -1.4394E-03 | -5.3124E-05 | 7.1367E-05 | -6.2088E-06 |
| 13 | 0.75348 | -7.4794E-03 | -6.9438E-03 | 9.5491E-03 | -3.6088E-03 | 6.7027E-04 | -6.2123E-05 | 2.2913E-06 |
| 14 | -6.1423 | -6.4411E-02 | 1.1584E-02 | -9.4024E-04 | 4.1629E-05 | -1.0641E-06 | 1.824E-08 | -2.5563E-10 |
| 15 | -6.2822 | -3.5213E-02 | 8.5452E-03 | -1.6035E-03 | 1.9535E-04 | -1.5661E-05 | 7.3114E-07 | -1.4448E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.85 | mm | 0.119 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.1 | mm | 0.0808 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -58.83 | mm | 0.471 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.22 | mm | 0.17 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -57.9216): nearly powerless element; printed -58.83,
  the table gives -57.92.
