# Miniature camera lens, 7 elements, 5.14 mm, f/2.15

- lens: USRE46710E/embodiment-5
- source: USRE46710E
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.14
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly system".
It has 7 elements and 14 aspheric surfaces. The focal length is 5.14 mm at f/2.15, with a half field
of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.217 | air | stop |
| 2 | 2.71621 | 0.26 | 1.64 / 23.3 | element 1, asphere |
| 3 | 2.15101 | 0.103 | air | asphere |
| 4 | 2.27786 | 0.986 | 1.535 / 56.3 | element 2, asphere |
| 5 | -15.8059 | 0.254 | air | asphere |
| 6 | -35.2609 | 0.465 | 1.64 / 23.3 | element 3, asphere |
| 7 | 5.5814 | 0.348 | air | asphere |
| 8 | 8.0565 | 0.605 | 1.544 / 55.9 | element 4, asphere |
| 9 | -7.688 | 0.325 | air | asphere |
| 10 | -1.68451 | 0.32 | 1.64 / 23.3 | element 5, asphere |
| 11 | -2.05421 | 0.05 | air | asphere |
| 12 | -96.5726 | 0.552 | 1.535 / 56.3 | element 6, asphere |
| 13 | -1.99441 | 0.327 | air | asphere |
| 14 | -15.6316 | 0.838 | 1.535 / 56.3 | element 7, asphere |
| 15 | 1.64243 | 0.8 | air | asphere |
| 16 | infinity | 0.2 | 1.516 / 64.1 |  |
| 17 | infinity | 0.504 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.94307 | 4.22104E-03 | 8.18256E-03 | -3.62816E-03 | -1.93304E-04 | 2.80938E-04 | 0 |
| 3 | -8.14898 | 1.39545E-04 | 8.94243E-03 | -3.89932E-03 | 1.41567E-03 | -3.6543E-04 | 0 |
| 4 | -5.17435 | -1.99725E-02 | 3.1827E-02 | -3.03093E-02 | 1.18767E-02 | 4.04056E-04 | -1.51237E-03 |
| 5 | -1 | -4.26316E-02 | 1.32633E-04 | 4.11359E-03 | -9.59248E-03 | 5.85395E-03 | -1.38569E-03 |
| 6 | 5 | -8.41662E-02 | 4.43291E-02 | -3.09328E-02 | 1.64999E-02 | -5.11371E-03 | 7.32908E-04 |
| 7 | -2.16226 | -6.27225E-02 | 3.20621E-02 | -1.39033E-02 | 3.77507E-03 | -9.82407E-04 | 1.60044E-04 |
| 8 | -1 | -2.88931E-02 | -9.55481E-03 | 3.69341E-03 | -1.22723E-03 | -3.32053E-04 | 1.55299E-04 |
| 9 | -15.498 | 3.11743E-03 | -2.02378E-02 | 3.30187E-03 | 1.79869E-04 | 1.9928E-05 | -2.07325E-05 |
| 10 | -1.99409 | 1.08699E-01 | -8.35968E-02 | 4.29345E-02 | -1.53165E-02 | 3.52109E-03 | -3.86084E-04 |
| 11 | -2.3249 | 3.61596E-02 | -2.70048E-02 | 1.27475E-02 | -3.94726E-03 | 7.97045E-04 | -6.933E-05 |
| 12 | -1 | -3.72783E-02 | 1.39695E-02 | -2.98708E-03 | 3.54044E-04 | -3.32583E-06 | -3.15763E-06 |
| 13 | -6.70032 | -6.14237E-03 | 1.04363E-04 | 4.00709E-03 | -1.3102E-03 | 1.63771E-04 | -7.55243E-06 |
| 14 | -10 | -3.17134E-02 | 2.82142E-03 | 1.22184E-05 | 2.92989E-05 | 3.22859E-07 | -4.49776E-07 |
| 15 | -6.56116 | -1.96973E-02 | 2.81696E-03 | -3.51826E-04 | 2.71673E-05 | -1.38977E-06 | 3.37955E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.14 | mm | 0.0206 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -19.69 | mm | 0.158 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.5 | mm | 0.06 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.09 | mm | 0.177 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.73 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
