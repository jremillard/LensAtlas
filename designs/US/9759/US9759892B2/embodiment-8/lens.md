# Wide-angle lens, 5 elements, 2.77 mm, f/2.4

- lens: US9759892B2/embodiment-8
- source: US9759892B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.77
- f_number: 2.4
- half_field_deg: 79.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 7 aspheric surfaces. The
focal length is 2.77 mm at f/2.4, with a half field of 79.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.665 | 0.92 | 1.691 / 54.7 | element 1 |
| 2 | 2.621 | 2.58 | air |  |
| 3 | -4.28 | 3.2 | 1.564 / 36.4 | element 2, asphere |
| 4 | -2.447 | 0.876 | air | asphere |
| 5 | -13.445 | 0.754 | 1.55 / 42.4 | element 3, asphere |
| 6 | -11.539 | 0.081 | air | asphere |
| 7 | infinity | 0.961 | air | stop |
| 8 | 8.935 | 3 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.595 | 2.483 | 1.661 / 20.4 | element 5, asphere |
| 10 | -4.601 | 1 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 1 | air |  |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 1.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -2.9067 | -7.6119E-03 | 3.8865E-04 | 5.0878E-05 | -6.2972E-06 |
| 4 | -3.8612 | -4.7067E-03 | 6.91E-04 | -4.1142E-05 | 1.4761E-06 |
| 5 | -1 | 3.2822E-02 | -1.1376E-02 | 2.5716E-03 | -3.704E-04 |
| 6 | -1 | -3.6424E-03 | -3.7993E-03 | 9.3628E-04 | -1.6201E-04 |
| 8 | -15.804 | -7.7643E-03 | -3.0492E-04 | 4.2796E-05 | -2.5766E-05 |
| 9 | -0.71928 | -1.0359E-02 | 2.3742E-03 | -8.2397E-04 | 2.3848E-04 |
| 10 | -0.37607 | 7.0949E-05 | 1.4689E-04 | -7.8029E-06 | 1.034E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.77 | mm | 0.0111 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.22 | mm | 0.0498 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 129.76 | mm | 1.04 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
