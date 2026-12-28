# Miniature camera lens, 5 elements, 9.71 mm, f/2.85

- lens: US10802251B2/embodiment-3
- source: US10802251B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.71
- f_number: 2.85
- half_field_deg: 15.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 9.71 mm at f/2.85, with a half field of 15.3 degrees.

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
- Half field: 15.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.221 | 1.648 | 1.545 / 56 | element 1, asphere |
| 2 | -3.525 | -0.29 | air | asphere |
| 3 | infinity | 0.395 | air | stop |
| 4 | -2.422 | 1.304 | 1.582 / 30.2 | element 2, asphere |
| 5 | -23.497 | 0.178 | air | asphere |
| 6 | 7.025 | 1.22 | 1.65 / 21.5 | element 3, asphere |
| 7 | 18.785 | 0.272 | air | asphere |
| 8 | -5.578 | 0.601 | 1.639 / 23.5 | element 4, asphere |
| 9 | -12.09 | 0.443 | air | asphere |
| 10 | -12.634 | 0.619 | 1.559 / 40.4 | element 5, asphere |
| 11 | 13.493 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.1965 | -2.9302E-03 | -1.811E-03 | 8.22E-04 | -5.2381E-04 | 1.1515E-04 | -1.248E-05 | 0 |
| 2 | -1.9743 | 2.1169E-02 | -9.3091E-03 | 2.6509E-03 | -1.2849E-03 | 4.5374E-04 | -6.2452E-05 | 0 |
| 4 | -2.0928 | 5.6333E-02 | -2.4195E-02 | 8.2011E-03 | -2.4106E-03 | 6.2247E-04 | -7.9879E-05 | 0 |
| 5 | -14.55 | 5.8327E-02 | -5.7175E-02 | 2.6372E-02 | -5.0679E-03 | -3.7894E-04 | 1.8863E-04 | 0 |
| 6 | 7.5337 | 1.277E-02 | -5.7611E-02 | 3.8114E-02 | -1.2187E-02 | 1.5618E-03 | -2.5143E-05 | 0 |
| 7 | -4.4314 | -2.2787E-02 | -1.037E-01 | 1.6901E-01 | -1.0814E-01 | 3.0253E-02 | -2.9832E-03 | 0 |
| 8 | -3.2468 | -5.7539E-03 | -1.5889E-01 | 3.2453E-01 | -2.5139E-01 | 8.3758E-02 | -9.9949E-03 | -2.6125E-05 |
| 9 | 49.993 | 5.0354E-03 | -1.0032E-01 | 2.4584E-01 | -2.1782E-01 | 9.1192E-02 | -1.869E-02 | 1.5911E-03 |
| 10 | -27.703 | -8.5672E-02 | -6.3909E-02 | 1.6228E-01 | -1.3515E-01 | 5.484E-02 | -1.1581E-02 | 1.1057E-03 |
| 11 | 47.913 | -6.7363E-02 | 2.2779E-03 | 2.5165E-02 | -2.2088E-02 | 8.7131E-03 | -1.6725E-03 | 1.2538E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.71 | mm | 0.0388 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.58 | mm | 0.133 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.82 | mm | 0.135 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.58 | mm | 0.0926 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
