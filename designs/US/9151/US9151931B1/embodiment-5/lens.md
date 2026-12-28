# Miniature camera lens, 5 elements, 4.21 mm, f/2.4

- lens: US9151931B1/embodiment-5
- source: US9151931B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.4
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.21 mm at f/2.4, with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.282 | air | stop |
| 2 | 1.593 | 0.483 | 1.535 / 55.7 | element 1, asphere |
| 3 | -21.698 | 0.082 | air | asphere |
| 4 | 5.57 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.814 | 0.617 | air | asphere |
| 6 | -16.31 | 0.698 | 1.544 / 55.9 | element 3, asphere |
| 7 | -30.335 | 0.231 | air | asphere |
| 8 | 2.062 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | 98.901 | 0.714 | air | asphere |
| 10 | -3.081 | 0.616 | 1.535 / 55.7 | element 5, asphere |
| 11 | 3.434 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.275 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.36554 | 2.7377E-04 | 1.204E-02 | 6.5093E-03 | 8.5822E-03 | -1.5481E-03 | 2.4296E-02 | -7.8472E-03 |
| 3 | -43.344 | 3.3991E-02 | 2.7196E-02 | -4.9366E-03 | -1.0136E-04 | -2.3831E-02 | 2.1903E-02 | -2.1618E-02 |
| 4 | -85.036 | -6.2642E-03 | 4.8463E-02 | -4.9252E-02 | -8.4393E-02 | 1.5421E-03 | 1.5125E-01 | -1.7039E-01 |
| 5 | -1.3498 | -3.2173E-02 | 1.2106E-01 | -4.9658E-02 | -5.285E-02 | 4.8363E-02 | -2.6032E-02 | 2.8404E-02 |
| 6 | 77.507 | -8.0734E-02 | 1.0277E-01 | -2.0825E-01 | 2.5731E-01 | -1.9442E-01 | 8.1829E-02 | -1.3904E-02 |
| 7 | 45.828 | -2.8169E-01 | 1.4147E-01 | -3.8102E-02 | -7.0472E-02 | 9.1222E-02 | -4.5963E-02 | 8.6262E-03 |
| 8 | -7.2012 | -8.3361E-02 | -2.4127E-03 | -1.4841E-02 | 7.0442E-04 | 3.8155E-05 | -1.9074E-04 | 2.8884E-04 |
| 9 | 74.318 | 2.9238E-02 | -6.4703E-02 | 2.9858E-02 | -1.3055E-02 | 3.1095E-03 | -1.0245E-04 | -3.9332E-05 |
| 10 | 1.0691 | -1.876E-01 | 9.7169E-02 | -5.2989E-02 | 4.7901E-02 | -2.6773E-02 | 6.8168E-03 | -6.5986E-04 |
| 11 | 1.0587 | -1.6017E-01 | 7.1968E-02 | -3.2294E-02 | 1.0365E-02 | -2.1376E-03 | 2.4293E-04 | -1.1617E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -65.99 | mm | 0.528 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
