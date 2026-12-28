# Miniature camera lens, 6 elements, 3.8 mm, f/1.98

- lens: US9268116B2/embodiment-3
- source: US9268116B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 1.98
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.8 mm at f/1.98, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.302 | air | stop |
| 2 | 1.63 | 0.529 | 1.565 / 58 | element 1, asphere |
| 3 | 8.54 | 0.178 | air | asphere |
| 4 | -4.322 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | -16.34 | 0.154 | air | asphere |
| 6 | 2.464 | 0.22 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.297 | 0.305 | air | asphere |
| 8 | -100 | 0.435 | 1.544 / 55.9 | element 4, asphere |
| 9 | -26.372 | 0.232 | air | asphere |
| 10 | -3.801 | 0.451 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.159 | 0.158 | air | asphere |
| 12 | 42.485 | 0.787 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.332 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.0547 | 2.3656E-01 | -2.6842E-01 | 4.2966E-01 | -5.4345E-01 | 4.1968E-01 | -1.4532E-01 |
| 3 | -1 | -1.88E-02 | -5.9563E-02 | 2.6364E-01 | -5.8416E-01 | 6.0304E-01 | -2.5082E-01 |
| 4 | 0.60413 | 4.3472E-02 | -2.6734E-02 | 1.7827E-01 | -4.8321E-01 | 5.7464E-01 | -2.5509E-01 |
| 5 | -30 | -1.6158E-02 | 1.1228E-01 | -1.2621E-01 | -7.4662E-02 | 2.4892E-01 | -1.4919E-01 |
| 6 | 1.6048 | -2.4823E-01 | 6.9329E-02 | -2.3613E-01 | 1.9929E-01 | -1.9173E-01 | 9.6073E-02 |
| 7 | 3 | -1.8523E-01 | -2.2977E-03 | -4.6234E-02 | 3.522E-03 | 1.2148E-02 | -8.0536E-04 |
| 8 | 0 | -1.0173E-01 | -2.7791E-02 | 6.9287E-02 | -2.855E-02 | 8.981E-04 | 5.0259E-03 |
| 9 | -10.92 | -5.5131E-02 | -9.4376E-02 | -2.7371E-02 | 5.0445E-02 | -1.6368E-04 | -2.6041E-03 |
| 10 | 0.40632 | 1.5093E-01 | -2.9416E-02 | -1.4399E-01 | 1.3773E-01 | -5.0099E-02 | 6.1875E-03 |
| 11 | -4.6987 | -8.1682E-02 | 1.866E-01 | -1.0734E-01 | 3.0925E-02 | -4.8953E-03 | 3.3156E-04 |
| 12 | 0 | -1.3853E-01 | 1.0607E-02 | 2.5646E-02 | -8.4316E-03 | 7.7498E-04 | 8.0095E-07 |
| 13 | -6.8336 | -7.6688E-02 | 2.8127E-02 | -8.5261E-03 | 1.6263E-03 | -1.8439E-04 | 9.0196E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.11 | mm | 0.0729 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -108.64 | mm | 0.869 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 65.69 | mm | 0.526 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.59 | mm | 0.0207 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
