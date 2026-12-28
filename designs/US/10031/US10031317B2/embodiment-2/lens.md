# Miniature camera lens, 3 elements, 3.88 mm, f/2.55

- lens: US10031317B2/embodiment-2
- source: US10031317B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.55
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly and
image capturing device". It has 3 elements and 6 aspheric surfaces. The focal length is 3.88 mm at
f/2.55, with a half field of 17.6 degrees.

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
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.948 | 0.521 | 1.544 / 55.9 | element 1, asphere |
| 2 | 19.628 | 0.04 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 15.631 | 0.435 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.402 | 0.808 | air | asphere |
| 6 | -1.102 | 0.58 | 1.614 / 25.6 | element 3, asphere |
| 7 | -1.301 | 0.2 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.2 |  |
| 9 | infinity | 0.923 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.8012 | 6.565E-02 | 3.2079E-01 | -9.5614E-01 | 1.599E+00 | -9.9983E-01 | 0 |
| 2 | 38.512 | -4.9348E-02 | -6.7973E-02 | 3.7366E-02 | 6.4102E-01 | -7.4734E-01 | 0 |
| 4 | -68.783 | -2.4327E-02 | 2.1246E-02 | -1.3059E-01 | 1.5257E+00 | -1.716E+00 | 0 |
| 5 | -61.677 | 2.7293E+00 | -2.1292E+01 | 1.4514E+02 | -5.802E+02 | 1.2666E+03 | -1.0836E+03 |
| 6 | 1.0694 | -1.3622E-01 | -4.5937E-01 | 2.4984E+00 | -7.7323E+00 | 9.8472E+00 | 3.2278E+00 |
| 7 | -0.471 | -8.3913E-02 | -2.9285E-01 | 8.7166E-01 | -1.6137E+00 | 1.388E+00 | -4.5135E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.44 | mm | 0.0195 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 105.84 | mm | 0.847 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 107.881): nearly afocal meniscus; rounding of the
  printed data alone spans 101.7 to 114.9 around 105.84.
