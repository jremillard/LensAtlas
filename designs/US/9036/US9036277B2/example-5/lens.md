# Wide-angle lens, 5 elements, 2.7 mm, f/2.4

- lens: US9036277B2/example-5
- source: US9036277B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.4
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.7 mm at f/2.4, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.169 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 3.791 | 0.85 | air | asphere |
| 3 | 4.328 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.815 | 2.284 | air | asphere |
| 5 | 4.078 | 1.336 | 1.535 / 56.1 | element 3, asphere |
| 6 | -3.905 | 0.948 | air | stop, asphere |
| 7 | 3.397 | 1.198 | 1.535 / 56.1 | element 4, asphere |
| 8 | -1.789 | 0.069 | air | asphere |
| 9 | -1.687 | 0.349 | 1.634 / 23.9 | element 5, asphere |
| 10 | -66.371 | 0.7 | air | asphere |
| 11 | infinity | 0.7 | 1.517 / 64.1 |  |
| 12 | infinity | 1.932 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -7.831E-04 | 5.038E-05 |
| 2 | 0 | 1.056E-02 | 6.703E-04 |
| 3 | 0 | -4.545E-02 | 3.313E-03 |
| 4 | 0 | -7.999E-02 | 6.665E-03 |
| 5 | 0 | -1.669E-02 | -3.93E-03 |
| 6 | 0 | -2.475E-02 | 1.566E-03 |
| 7 | 0 | -2.968E-02 | -4.23E-03 |
| 8 | 0 | 1.775E-02 | 3.028E-03 |
| 9 | 0 | 5.003E-02 | -6.319E-05 |
| 10 | 0 | 1.433E-02 | -7.012E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.24 | mm | 0.0739 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.37 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.38 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
