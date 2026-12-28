# Miniature camera lens, 4 elements, 3.65 mm, f/2.45

- lens: US8520321B2/example-5
- source: US8520321B2
- example: Working Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.45
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.65 mm at f/2.45.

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
| 2 | 1.8233 | 0.693 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -4.1288 | 0.04 | air | 2 in the patent, asphere |
| 4 | -500 | 0.358 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 2.47578 | 0.64 | air | 4 in the patent, asphere |
| 6 | -3.2849 | 0.825 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -1.30941 | 0.168 | air | 6 in the patent, asphere |
| 8 | 1.9103 | 0.51 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 0.86879 | 0.32 | air | 8 in the patent, asphere |
| 10 | infinity | 0.1 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.869 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.038314 | 0 | -2.7578E-02 | 0 | -5.0031E-02 | 0 | 3.1035E-02 | 0 |
| 3 | 10 | 0 | -4.5318E-02 | 0 | -5.561E-03 | 0 | 2.9465E-02 | 0 |
| 4 | 10 | 1.364E-03 | -3.8169E-02 | -9.942E-03 | 1.0372E-02 | 3.895E-02 | 6.8384E-02 | -5.4937E-02 |
| 5 | 0.059076 | 1.2146E-02 | -1.2496E-02 | 5.0716E-02 | -2.8342E-02 | -2.9583E-02 | 5.4934E-02 | 3.9989E-02 |
| 6 | 5.87537 | 4.2328E-02 | 4.7381E-02 | -8.2226E-02 | 1.2471E-02 | 1.5907E-02 | 7.596E-03 | 4.044E-03 |
| 7 | -3.19101 | -2.072E-03 | -6.053E-02 | 8.4497E-02 | -1.26169E-01 | 6.5231E-02 | -3.539E-03 | 1.2507E-02 |
| 8 | -10 | -5.113E-02 | -1.63644E-01 | 7.5441E-02 | -1.1874E-02 | 1.5844E-02 | 3.14E-04 | -5.091E-03 |
| 9 | -3.55669 | -4.8618E-02 | -1.71256E-01 | 1.60526E-01 | -4.4371E-02 | -1.1498E-02 | 8.629E-03 | -1.614E-03 |

| surface | A10 | A12 | A16 | A18 |
|---|---|---|---|---|
| 2 | -7.1997E-02 | -1.7014E-02 | 0 | 0 |
| 3 | -6.7444E-02 | 7.204E-03 | 5.236E-03 | -9.127E-03 |
| 4 | -4.696E-03 | 0 | 0 | 0 |
| 5 | -3.2443E-02 | 0 | 0 | 0 |
| 6 | -1.3424E-02 | 0 | 0 | 0 |
| 7 | -8.258E-03 | 0 | 0 | 0 |
| 8 | 1.183E-03 | 0 | 0 | 0 |
| 9 | 1.24E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.973 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.456 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.539 | mm | 0.0283 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.921 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `f_element2` (calculated -4.01126): table 11 f2 matches an index of 1.62 for
  lens 2, while the prescription prints 1.614, which gives -4.011.
