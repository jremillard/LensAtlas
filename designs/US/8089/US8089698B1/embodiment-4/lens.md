# Wide-angle lens, 4 elements, 0.69 mm, f/2

- lens: US8089698B1/embodiment-4
- source: US8089698B1
- example: Embodiment 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.69
- f_number: 2
- half_field_deg: 80
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle optical lens assembly".
It has 4 elements and 8 aspheric surfaces. The focal length is 0.69 mm at f/2, with a half field of
80 degrees.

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
- Half field: 80.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.8909 | 1.3 | 1.53 / 55.8 | element 1, asphere |
| 2 | 0.70062 | 2.156 | air | asphere |
| 3 | 3.0065 | 1.476 | 1.634 / 23.8 | element 2, asphere |
| 4 | -10.1667 | 0.716 | air | asphere |
| 5 | infinity | 0.159 | air | stop |
| 6 | 3.2961 | 0.88 | 1.514 / 56.8 | element 3, asphere |
| 7 | 128.437 | 0.118 | air | asphere |
| 8 | 2.96919 | 1.194 | 1.514 / 56.8 | element 4, asphere |
| 9 | -1.13496 | 0.401 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.406 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -5.84791 | -1.61005E-03 | 1.8523E-05 | 3.25524E-07 | -5.76104E-09 |
| 2 | -0.917395 | -4.03922E-02 | -2.4645E-03 | 1.73357E-03 | -5.66766E-04 |
| 3 | -0.359662 | -4.74113E-03 | 4.43449E-03 | -3.04741E-04 | -1.35792E-05 |
| 4 | -1 | 2.13909E-02 | -1.9399E-03 | -2.68589E-04 | 2.12823E-04 |
| 6 | 1.68094 | -2.66969E-03 | 1.14775E-02 | -1.07163E-02 | 2.85559E-03 |
| 7 | -1 | -8.16151E-02 | -6.57381E-02 | 7.46727E-02 | -1.88749E-02 |
| 8 | -1 | -1.49597E-01 | 6.62732E-02 | -1.27487E-01 | 3.89862E-02 |
| 9 | -0.57781 | 1.9837E-01 | -2.94581E-02 | -3.09593E-02 | 1.0684E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.69 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.59 | mm | 0.0127 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.83 | mm | 0.0306 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.57 | mm | 0.0526 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
