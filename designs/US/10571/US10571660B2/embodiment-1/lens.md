# Wide-angle lens, 5 elements, 2.19 mm, f/2.25

- lens: US10571660B2/embodiment-1
- source: US10571660B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- f_number: 2.25
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.19 mm at f/2.25, with a half field of 47.5 degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.04 | air | stop |
| 2 | 1.619 | 0.38 | 1.545 / 56.1 | element 1, asphere |
| 3 | 15.067 | -0.001 | air | asphere |
| 4 | infinity | 0.181 | air |  |
| 5 | -4.555 | 0.534 | 1.544 / 56 | element 2, asphere |
| 6 | -1.219 | 0.231 | air | asphere |
| 7 | -0.45 | 0.3 | 1.669 / 19.5 | element 3, asphere |
| 8 | -0.603 | 0.03 | air | asphere |
| 9 | 1.379 | 0.3 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.603 | 0.03 | air | asphere |
| 11 | 0.608 | 0.532 | 1.544 / 56 | element 5, asphere |
| 12 | 1.271 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0193 | -1.0616E-01 | -2.9045E-01 | 8.4706E-01 | -4.4226E+00 | 0 | 0 | 0 |
| 3 | -55.328 | -3.0635E-01 | -8.7079E-01 | 5.1068E-01 | -4.7947E+00 | 0 | 0 | 0 |
| 5 | -68.97 | -5.029E-01 | -2.5805E+00 | 1.1665E+01 | -5.6171E+01 | 8.861E+01 | -4.1566E+01 | -4.7768E-02 |
| 6 | -18.357 | -1.3527E+00 | 2.4869E+00 | -7.8283E+00 | 1.3772E+01 | -1.0186E+01 | 2.5862E+00 | 0 |
| 7 | -2.1587 | -6.0083E-01 | -3.8188E-01 | 3.1917E+00 | -2.6863E+00 | 4.17E-01 | 1.9772E-01 | 0 |
| 8 | -2.191 | -2.2544E-01 | -3.0028E-01 | 2.0542E+00 | -2.9702E+00 | 1.558E+00 | 0 | 0 |
| 9 | -2.3965 | -5.6143E-01 | 8.4651E-01 | -1.213E+00 | 1.102E+00 | -6.6753E-01 | 2.3568E-01 | -3.2583E-02 |
| 10 | -5.302 | -2.806E-01 | 2.6643E-01 | -2.4326E-01 | 1.3512E-01 | -4.2107E-02 | 7.0179E-03 | -4.9002E-04 |
| 11 | -4.8161 | -2.0612E-01 | 8.5384E-02 | -3.3996E-02 | 1.5832E-02 | -4.6383E-03 | 7.0803E-04 | -4.5463E-05 |
| 12 | -7.7491 | -3.4072E-02 | -2.5672E-02 | 2.2341E-02 | -7.9231E-03 | 1.1257E-03 | -1.6041E-05 | -5.6953E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.3 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.61 | mm | 0.101 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -12.3855): thick steep meniscus of weak power; the
  printed f3 (1-2% off) is within its sensitivity to the rounded radii and index.
