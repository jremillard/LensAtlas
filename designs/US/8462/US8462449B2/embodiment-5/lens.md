# Miniature camera lens, 3 elements, 4.37 mm, f/2.85

- lens: US8462449B2/embodiment-5
- source: US8462449B2
- example: Embodiment 5, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.37
- f_number: 2.85
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 4.37 mm at f/2.85, with a half field of
37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.92105 | 0.695 | 1.514 / 56.8 | element 1, asphere |
| 3 | -20.79 | 0.731 | air | asphere |
| 4 | -0.53953 | 0.297 | 1.634 / 23.8 | element 2, asphere |
| 5 | -0.86471 | 0.068 | air | asphere |
| 6 | 2.82964 | 1.78 | 1.53 / 55.8 | element 3, asphere |
| 7 | -9.9399 | 0.9 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 |  |
| 9 | infinity | 0.874 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -10.9327 | 1.52203E-01 | -1.94465E-01 | 1.13389E-01 | -1.08349E-01 | 1.35801E-03 |
| 3 | 181.219 | -8.77749E-02 | -2.14316E-01 | 2.16338E-01 | -1.33652E-01 | 0 |
| 4 | -1.2102 | 8.90232E-02 | -5.17466E-02 | 4.06331E-01 | -8.02296E-02 | -1.95188E-01 |
| 5 | -1.37297 | -4.89971E-02 | 3.13834E-01 | -7.63431E-02 | 3.96914E-02 | -3.6367E-02 |
| 6 | -42.7901 | -1.57586E-02 | 5.05811E-03 | -1.34203E-03 | 3.19065E-04 | -3.42491E-05 |
| 7 | 0.665512 | -1.42947E-02 | 3.92202E-04 | 7.55476E-05 | -4.41071E-05 | 2.51814E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.37 | mm | 0.0175 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.37 | mm | 0.035 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
