# Miniature camera lens, 5 elements, 5.77 mm, f/2.55

- lens: US9864171B2/embodiment-5
- source: US9864171B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.77
- f_number: 2.55
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.77 mm at f/2.55, with a half field of 20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.477 | air | stop |
| 2 | 1.546 | 0.775 | 1.544 / 55.9 | element 1, asphere |
| 3 | 26.184 | 0.172 | air | asphere |
| 4 | 11.517 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.47 | 0.25 | air | asphere |
| 6 | 32.469 | 0.746 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.869 | 1.064 | air | asphere |
| 8 | -89.654 | 0.461 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.888 | 0.104 | air | asphere |
| 10 | 8.875 | 0.735 | 1.639 / 23.5 | element 5, asphere |
| 11 | -85.981 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2383 | 7.8605E-04 | 9.3296E-03 | -2.2174E-03 | -1.8722E-03 | 1.9789E-03 | 0 | 0 |
| 3 | -78.184 | -9.1337E-02 | 2.2939E-01 | -2.2666E-01 | 1.0213E-01 | -8.6224E-03 | -5.1449E-03 | 0 |
| 4 | 27.294 | -2.7447E-01 | 9.3004E-01 | -1.2585E+00 | 9.661E-01 | -3.7248E-01 | 4.0933E-02 | 0 |
| 5 | 1.9279 | -2.6335E-01 | 9.7082E-01 | -1.3344E+00 | 1.206E+00 | -4.6245E-01 | 0 | 0 |
| 6 | -90 | -9.3068E-02 | 9.1462E-02 | 2.3971E-01 | -5.9908E-01 | 6.0951E-01 | -2.3452E-01 | 0 |
| 7 | 38.34 | -2.6406E-02 | 2.1737E-02 | 5.5912E-02 | -1.148E-01 | 1.1704E-01 | -5.2694E-02 | 0 |
| 8 | 66 | -1.4579E-01 | -6.06E-02 | 5.6341E-02 | -1.2079E-02 | 1.3682E-04 | 2.7946E-04 | -9.836E-04 |
| 9 | -0.37296 | -1.487E-01 | 2.4822E-03 | 4.1844E-02 | -3.0381E-02 | 1.0014E-02 | -1.6247E-03 | 7.9101E-05 |
| 10 | -47.132 | -9.9835E-02 | 9.3684E-02 | -4.9017E-02 | 1.2874E-02 | -2.1059E-03 | 2.0096E-04 | -2.3469E-05 |
| 11 | -84 | -9.4121E-02 | 6.2208E-02 | -2.239E-02 | 3.6874E-03 | -2.8247E-04 | -3.9217E-06 | 1.3525E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.77 | mm | 0.0231 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.72 | mm | 0.0618 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.79 | mm | 0.11 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.13 | mm | 0.041 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.63 | mm | 0.101 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
