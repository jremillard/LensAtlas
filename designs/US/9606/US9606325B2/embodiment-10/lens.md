# Miniature camera lens, 5 elements, 6.22 mm, f/2.65

- lens: US9606325B2/embodiment-10
- source: US9606325B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.22
- f_number: 2.65
- half_field_deg: 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.22 mm at f/2.65, with a half field of 18.4 degrees.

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
- Half field: 18.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop |
| 2 | 1.633 | 0.983 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.659 | 0.044 | air | asphere |
| 4 | 9.666 | 0.286 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.929 | 0.451 | air | asphere |
| 6 | -3.513 | 0.25 | 1.535 / 55.7 | element 3, asphere |
| 7 | -7.704 | 1.093 | air | asphere |
| 8 | -7.775 | 0.809 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.809 | 0.36 | air | asphere |
| 10 | 21.387 | 0.269 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.27 | 0.848 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.36451 | 6.6533E-03 | 1.5087E-02 | -2.5467E-02 | 2.2322E-02 | -7.1768E-03 | 0 |
| 3 | 13.624 | 8.4167E-02 | -1.6022E-01 | 2.3255E-01 | -1.5989E-01 | 3.8259E-02 | 0 |
| 4 | -78.915 | 3.3365E-02 | -1.5817E-01 | 3.1837E-01 | -2.3566E-01 | 5.1882E-02 | 0 |
| 5 | -2.5411 | 1.2273E-02 | 9.5687E-02 | -1.9993E-01 | 5.5769E-01 | -3.5707E-01 | 0 |
| 6 | 3.3942 | 9.995E-02 | -6.8569E-03 | 2.3802E-02 | 2.3318E-01 | -1.8477E-01 | 0 |
| 7 | 27.878 | 1.0303E-01 | 1.3117E-02 | -9.4318E-04 | 1.3485E-01 | -9.396E-02 | 0 |
| 8 | 27.164 | -1.1456E-02 | -2.7287E-02 | 1.2633E-02 | 1.2417E-03 | 2.931E-04 | 0 |
| 9 | -5.4928 | -6.122E-04 | -4.7179E-02 | 3.1034E-02 | -9.9029E-03 | 1.5065E-03 | 0 |
| 10 | 89.842 | -1.354E-01 | 2.5257E-02 | 1.4448E-02 | -8.313E-03 | 1.2088E-03 | 6.616E-05 |
| 11 | 0.12293 | -1.8138E-01 | 7.815E-02 | -2.453E-02 | 5.2421E-03 | -8.1447E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.22 | mm | 0.0249 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.83 | mm | 0.0306 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.33 | mm | 0.0986 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.82 | mm | 0.0866 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.13 | mm | 0.057 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
