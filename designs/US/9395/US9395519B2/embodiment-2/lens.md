# Miniature camera lens, 6 elements, 4.78 mm, f/1.87

- lens: US9395519B2/embodiment-2
- source: US9395519B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.78
- f_number: 1.87
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.78 mm at f/1.87, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.399 | air | stop |
| 2 | 2.089 | 0.534 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.879 | 0.125 | air | asphere |
| 4 | 2.641 | 0.498 | 1.544 / 55.9 | element 2, asphere |
| 5 | 108.327 | 0.05 | air | asphere |
| 6 | -41.588 | 0.307 | 1.65 / 21.5 | element 3, asphere |
| 7 | 4.672 | 0.452 | air | asphere |
| 8 | 8.525 | 0.396 | 1.639 / 23.5 | element 4, asphere |
| 9 | 8.61 | 0.585 | air | asphere |
| 10 | 5.925 | 1.152 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.481 | 0.14 | air | asphere |
| 12 | -4.243 | 0.492 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.359 | 0.6 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.24189 | -1.3585E-02 | 1.334E-03 | -2.9035E-03 | -3.7414E-05 | 1.5342E-04 | 7.1146E-06 | 2.7019E-06 |
| 3 | -2.8203 | -8.2237E-02 | 4.8439E-03 | 8.9557E-03 | 1.9917E-03 | -1.528E-03 | 7.6787E-06 | 6.9219E-06 |
| 4 | -15.018 | -1.667E-02 | -1.2793E-01 | 1.2202E-01 | -3.8992E-02 | 2.0959E-03 | 8.7312E-06 | 1.5208E-07 |
| 5 | -88.779 | -1.314E-01 | 1.5366E-01 | -1.2304E-01 | 4.5735E-02 | -7.0274E-03 | -1.2364E-05 | -2.3904E-05 |
| 6 | 90 | -5.8722E-02 | 2.1826E-01 | -2.3697E-01 | 9.4868E-02 | -4.0783E-03 | -5.1825E-03 | 7.8428E-04 |
| 7 | 8.6183 | 5.5596E-04 | 9.9306E-02 | -1.5345E-01 | 9.4768E-02 | -2.4645E-02 | 1.2156E-03 | 5.2802E-04 |
| 8 | 12.019 | -1.2024E-01 | 1.3344E-01 | -1.8315E-01 | 1.838E-01 | -1.1444E-01 | 3.9469E-02 | -5.7245E-03 |
| 9 | 12.315 | -1.2415E-01 | 9.9722E-02 | -1.0513E-01 | 8.0817E-02 | -3.8688E-02 | 1.0683E-02 | -1.2742E-03 |
| 10 | 0.67186 | -2.2184E-02 | 2.2355E-02 | -1.89E-02 | 7.4009E-03 | -2.0625E-03 | 3.5969E-04 | -2.5866E-05 |
| 11 | -8.9684 | 4.6252E-03 | 3.7467E-02 | -1.935E-02 | 4.1106E-03 | -3.9329E-04 | 9.3389E-06 | 5.3251E-07 |
| 12 | 1.0068 | 1.3629E-02 | -1.4556E-02 | 1.1582E-02 | -3.5636E-03 | 5.6019E-04 | -4.5472E-05 | 1.5154E-06 |
| 13 | -8.2715 | -2.766E-02 | 4.3893E-03 | -9.5287E-05 | -1.5529E-04 | 3.2251E-05 | -2.5503E-06 | 7.1544E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.78 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.29 | mm | 0.0903 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.44 | mm | 0.0515 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 478.23 | mm | 3.83 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.83 | mm | 0.0146 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
