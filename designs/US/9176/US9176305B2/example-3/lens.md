# Camera lens, 6 elements, 4.22 mm

- lens: US9176305B2/example-3
- source: US9176305B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements and 4 aspheric surfaces. The focal length is 4.22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.0129 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2427 | 1.5 | air |  |
| 3 | 13.4957 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -10.1818 | 0.3534 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -15.9152 | 0.8 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 4.2073 | 0.5 | air | asphere |
| 8 | infinity | 2.9 | 1.755 / 52.3 | element 4 |
| 9 | -5.3446 | 0.15 | air |  |
| 10 | 4.4186 | 2.85 | 1.53389 / 56 | element 5, asphere |
| 11 | -5.3999 | 1 | air | asphere |
| 12 | -5.755 | 0.8 | 1.92286 / 18.9 | element 6 |
| 13 | -69.4406 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.3017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.6677331E-02 | -9.7197044E-02 | 9.5848527E-02 | -5.8923384E-02 | 2.1062742E-02 | -3.2709489E-03 |
| 7 | -1 | 8.0900739E-04 | -3.4328187E-02 | 1.0433354E-02 | 4.8917749E-03 | -3.2515191E-03 | 5.2449069E-04 |
| 10 | -1 | 5.3048187E-04 | 4.2020115E-04 | -1.0424387E-03 | 6.7423158E-04 | -1.6889531E-04 | 1.8982183E-05 |
| 11 | -1 | 9.9294267E-03 | -9.1212758E-03 | 5.1569905E-03 | -1.5994216E-03 | 2.9187101E-04 | -2.1526746E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0169 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.91 | mm | 0.0553 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.34 | mm | 0.0427 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.08 | mm | 0.0566 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
