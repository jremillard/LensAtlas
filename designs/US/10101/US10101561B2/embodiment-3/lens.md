# Miniature camera lens, 5 elements, 3.35 mm, f/2.2

- lens: US10101561B2/embodiment-3
- source: US10101561B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.35
- f_number: 2.2
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical imaging
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.35 mm at f/2.2, with a half
field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | air |  |
| 2 | infinity | -0.16 | air | stop |
| 3 | 1.172 | 0.479 | 1.544 / 56 | element 1, asphere |
| 4 | 8.872 | 0.03 | air | asphere |
| 5 | 38.922 | 0.195 | 1.65 / 21.4 | element 2, asphere |
| 6 | 3.202 | 0.295 | air | asphere |
| 7 | -29.017 | 0.29 | 1.65 / 21.4 | element 3, asphere |
| 8 | 71.504 | 0.491 | air | asphere |
| 9 | -9.666 | 0.586 | 1.544 / 56 | element 4, asphere |
| 10 | -0.95 | 0.205 | air | asphere |
| 11 | -4.597 | 0.33 | 1.544 / 56 | element 5, asphere |
| 12 | 1.09 | 0.38 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.167 |  |
| 14 | infinity | 0.425 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -7.3032 | 5.4995E-01 | -9.553E-01 | 1.7778E+00 | -2.6835E+00 | 2.5611E+00 | -1.7283E+00 |
| 4 | 108.3 | -2.3465E-01 | -2.2344E-01 | 6.7115E+00 | -2.5331E+01 | 3.6318E+01 | -1.8996E+01 |
| 5 | -78.511 | -1.0387E-01 | 3.5714E-01 | 4.9115E+00 | -2.0513E+01 | 3.0079E+01 | -1.5186E+01 |
| 6 | 13.248 | 1.4748E-02 | 7.6289E-01 | -1.9302E+00 | 5.5979E+00 | -1.0043E+01 | 8.1314E+00 |
| 7 | 139.55 | -3.1986E-01 | 5.9614E-02 | 4.2589E-01 | -2.8265E+00 | 6.6074E+00 | -5.2382E+00 |
| 8 | -141.53 | -2.3878E-01 | 9.649E-02 | -4.85E-02 | -2.1877E-01 | 6.8488E-01 | -4.0041E-01 |
| 9 | -50.325 | -2.832E-02 | 2.0047E-01 | -4.1564E-01 | 2.7288E-01 | -7.206E-02 | 6.687E-03 |
| 10 | -6.106 | -1.2992E-01 | 4.9726E-01 | -6.4484E-01 | 3.939E-01 | -1.1833E-01 | 1.4047E-02 |
| 11 | -200 | -7.246E-02 | -1.452E-02 | 3.8511E-02 | -1.569E-02 | 2.59E-03 | -1.6E-04 |
| 12 | -5.7726 | -1.4138E-01 | 7.6866E-02 | -2.869E-02 | 6.472E-03 | -7.9E-04 | 3.91E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.35 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42 | mm | 0.0194 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.321 | mm | 0.0426 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.372 | mm | 0.251 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.883 | mm | 0.0151 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.58 | mm | 0.0126 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `f_element2` (calculated -5.37931), `f_element3` (calculated -31.719): all
  low-Abbe elements print about 1% shorter focal lengths than the d-line index gives, while V=56
  elements match; consistent with computation near 546-555 nm (no wavelength stated).
