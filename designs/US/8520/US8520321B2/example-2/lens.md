# Miniature camera lens, 4 elements, 3.679 mm, f/2.47

- lens: US8520321B2/example-2
- source: US8520321B2
- example: Working Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.679
- f_number: 2.47
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.679 mm at f/2.47.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.91786 | 0.693 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -3.01622 | 0.04 | air | 2 in the patent, asphere |
| 4 | -11.2641 | 0.415 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 2.59111 | 0.637 | air | 4 in the patent, asphere |
| 6 | -4.85985 | 0.75 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -1.06398 | 0.218 | air | 6 in the patent, asphere |
| 8 | 24.60156 | 0.543 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 1.07022 | 0.24 | air | 8 in the patent, asphere |
| 10 | infinity | 0.1 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.869 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.203311 | 0 | -3.1173E-02 | 0 | -5.4654E-02 | 0 | 2.7609E-02 | 0 |
| 3 | 3.98575 | 0 | -3.7506E-02 | 0 | 2.3093E-02 | 0 | 3.3673E-02 | 0 |
| 4 | 10 | -8.827E-03 | -1.7127E-02 | -1.262E-03 | 1.4033E-02 | 4.6066E-02 | 7.7634E-02 | -5.0937E-02 |
| 5 | -0.144739 | 1.1233E-02 | -1.8959E-02 | 6.6302E-02 | -2.6322E-02 | -3.7454E-02 | 4.3008E-02 | 3.4881E-02 |
| 6 | 0.08247 | 7.727E-03 | 6.6852E-02 | -6.7341E-02 | 1.2494E-02 | 6.733E-03 | -1.738E-03 | 1.91E-03 |
| 7 | -3.50499 | -3.088E-03 | -6.4641E-02 | 8.7165E-02 | -1.21029E-01 | 6.9815E-02 | -1.214E-03 | 8.789E-03 |
| 8 | -10 | -3.0499E-02 | -1.88817E-01 | 7.4302E-02 | -8.988E-03 | 1.6392E-02 | 6.76E-04 | -4.966E-03 |
| 9 | -6.73116 | 3.7072E-02 | -2.38265E-01 | 1.77311E-01 | -4.5915E-02 | -1.1896E-02 | 9.199E-03 | -1.165E-03 |

| surface | A10 | A12 | A16 | A18 |
|---|---|---|---|---|
| 2 | -7.0669E-02 | 1.462E-03 | 0 | 0 |
| 3 | -7.8325E-02 | 1.4505E-02 | 9.587E-03 | -9.12E-03 |
| 4 | -1.6743E-02 | 0 | 0 | 0 |
| 5 | -2.2098E-02 | 0 | 0 | 0 |
| 6 | -3.67E-03 | 0 | 0 | 0 |
| 7 | -7.185E-03 | 0 | 0 | 0 |
| 8 | 1.088E-03 | 0 | 0 | 0 |
| 9 | -1.63E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.679 | mm | 0.0147 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.306 | mm | 0.0184 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.391 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.384 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 2.921 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
