# Miniature camera lens, 5 elements, 5.35 mm, f/2.88

- lens: US8427569B2/example-1
- source: US8427569B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.35
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image pickup lens, image
pickup apparatus, and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.35 mm at f/2.88.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.868 | 0.99 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -12.867 | 0.03 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | -77.808 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.13 | 0.52 | air | asphere |
| 6 | -7.802 | 0.49 | 1.632 / 23.4 | element 3, asphere |
| 7 | -5.364 | 0.45 | air | asphere |
| 8 | -3.734 | 0.89 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.726 | 0.67 | air | asphere |
| 10 | -3.739 | 0.5 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 3.354 | 0.6 | air | asphere |
| 12 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.350956 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.086114 | -3.6919E-03 | -1.143E-03 | -2.9234E-03 | 6.6419E-04 | 3.5265E-04 | -7.1249E-04 |
| 2 | -30 | 4.4743E-03 | 5.9395E-03 | -2.09E-03 | -8.7392E-03 | -4.9763E-03 | 6.9078E-03 |
| 4 | -30 | 8.271E-03 | 4.1884E-02 | -2.6557E-02 | -6.8997E-03 | 9.5617E-03 | 7.3542E-05 |
| 5 | -2.3003 | 2.2682E-02 | 5.437E-02 | -3.2869E-02 | 2.4226E-02 | -1.222E-03 | 2.9419E-04 |
| 6 | 8.2463 | -4.3229E-02 | -4.0332E-03 | 1.5689E-02 | -3.7481E-03 | -8.8751E-03 | 7.6279E-03 |
| 7 | 2.9935 | -2.2578E-02 | 3.041E-03 | 2.1938E-03 | -2.6762E-04 | -1.4594E-04 | 1.059E-04 |
| 8 | 0.30708 | -8.5437E-03 | 2.6674E-03 | -6.8745E-04 | 4.3849E-05 | 8.9749E-05 | 2.8962E-07 |
| 9 | -3.572 | -3.5914E-02 | 1.033E-02 | -2.0492E-03 | 3.6205E-04 | -3.2677E-06 | -7.4676E-07 |
| 10 | -2.0269 | -3.5375E-02 | 9.3988E-03 | -4.0696E-04 | -1.4538E-04 | 2.6796E-05 | -1.4283E-06 |
| 11 | -21.437 | -2.9215E-02 | 4.9291E-03 | -6.8365E-04 | 6.2355E-05 | -4.4044E-06 | 1.8806E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.35 | mm | 0.0214 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.35 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Image height 3.528 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
