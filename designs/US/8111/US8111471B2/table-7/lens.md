# Miniature camera lens, 4 elements, 2.78 mm, f/2.88

- lens: US8111471B2/table-7
- source: US8111471B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is 2.78 mm at
f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.852 | 0.25 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.54 / 33 | element 2 |
| 4 | 1.927 | 0.484 | air | asphere |
| 5 | -1.449 | 0.557 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -1.31 | 0.485 | air | asphere |
| 7 | 1.784 | 0.4 | 1.547 / 56 | element 4, asphere |
| 8 | 0.896 | 0.265 | air | asphere |
| 9 | infinity | 0.3 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.115055 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.77589 | -8.9634E-02 | -3.6079E-01 | 9.3422E-01 | -4.3858E+00 | 0 | 0 |
| 4 | 10.578 | 7.4619E-02 | 4.5346E-01 | -2.2408E+00 | 1.0808E+01 | 0 | 0 |
| 5 | -0.94671 | -5.0836E-01 | -2.7534E-01 | -4.4126E-01 | 4.7189E+00 | -2.6483E+01 | 6.0369E+01 |
| 6 | 0.71531 | -3.5633E-01 | 6.9867E-01 | -1.0219E+00 | 5.2662E-01 | 1.2897E+00 | -8.0978E-01 |
| 7 | -23.848 | -6.2334E-01 | 3.7834E-01 | -2.2158E-03 | -5.6302E-02 | 1.2837E-02 | 0 |
| 8 | -6.7701 | -2.4272E-01 | 1.2012E-01 | -5.7743E-02 | 1.858E-02 | -2.4483E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.12 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, stop.
