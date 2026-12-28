# Wide-angle lens, 6 elements, 3.21 mm, f/2.45

- lens: US10007093B2/embodiment-7
- source: US10007093B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.21
- f_number: 2.45
- half_field_deg: 53.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.21 mm at f/2.45, with a half field of 53.6 degrees.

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
- Half field: 53.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.04 | 1.768 | 1.66 / 20.4 | element 1, asphere |
| 2 | -68.979 | 0.647 | air | asphere |
| 3 | infinity | -0.001 | air | stop |
| 4 | 3.972 | 0.25 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.104 | 0.05 | air | asphere |
| 6 | 8.408 | 0.7 | 1.535 / 55.7 | element 3, asphere |
| 7 | -4.808 | 0.05 | air | asphere |
| 8 | 8.366 | 0.654 | 1.544 / 55.9 | element 4, asphere |
| 9 | -6.007 | 0.05 | air | asphere |
| 10 | 4.385 | 0.4 | 1.56 / 40 | element 5, asphere |
| 11 | 40.926 | 1.282 | air | asphere |
| 12 | -1.997 | 0.5 | 1.66 / 20.4 | element 6, asphere |
| 13 | 12.206 | 0.2 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.277 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -50 | 8.6096E-03 | -4.4337E-04 | 2.3782E-05 | -1.4437E-08 |
| 2 | 1 | 4.9098E-02 | -6.4282E-03 | 2.0816E-03 | 7.7149E-04 |
| 4 | 8.8326 | -3.1973E-02 | -7.1784E-02 | -4.4529E-02 | -6.977E-03 |
| 5 | 10.711 | 6.2997E-02 | -1.1763E-01 | 2.553E-03 | -4.5409E-03 |
| 6 | 6.4746 | 7.2906E-02 | -6.736E-03 | -4.6302E-02 | 2.581E-02 |
| 7 | 7.6046 | -1.4876E-01 | 1.4832E-02 | -2.0816E-02 | 2.8691E-02 |
| 8 | -23.322 | -4.5935E-02 | -4.9284E-02 | 2.6563E-02 | -3.1344E-03 |
| 9 | 1.7046 | -5.1987E-02 | -2.1801E-02 | -1.9916E-02 | 8.8211E-03 |
| 10 | -46.255 | -4.1109E-02 | -9.1503E-02 | 2.6367E-02 | -3.592E-03 |
| 11 | -1 | 1.4894E-02 | -8.259E-02 | 3.9301E-02 | -7.0284E-03 |
| 12 | 0.65443 | -8.4257E-02 | 3.9218E-03 | -1.2453E-02 | 3.862E-03 |
| 13 | -1 | -4.234E-02 | 2.9344E-03 | 1.8921E-04 | -1.9683E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.21 | mm | 0.0128 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.53 | mm | 0.236 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 106.93 | mm | 0.855 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.83 | mm | 0.0466 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.54 | mm | 0.0523 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.74 | mm | 0.0699 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.56 | mm | 0.0205 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
