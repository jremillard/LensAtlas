# Miniature camera lens, 6 elements, 5 mm, f/2.5

- lens: US9588318B2/embodiment-7
- source: US9588318B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 2.5
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5 mm at f/2.5, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.311 | air | stop |
| 2 | 1.75 | 0.621 | 1.587 / 59.6 | element 1, asphere |
| 3 | 11.044 | 0.03 | air | asphere |
| 4 | 6.079 | 0.25 | 1.839 / 23.9 | element 2, asphere |
| 5 | 3.054 | 0.368 | air | asphere |
| 6 | -15.179 | 0.626 | 1.639 / 23.5 | element 3, asphere |
| 7 | -17.173 | 0.359 | air | asphere |
| 8 | 5.721 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | 4.528 | 0.301 | air | asphere |
| 10 | 3.274 | 0.42 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.305 | 0.652 | air | asphere |
| 12 | 2.454 | 0.531 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.484 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3994 | -1.2724E-02 | 3.9968E-02 | -1.7666E-01 | 3.8334E-01 | -4.7327E-01 | 3.067E-01 | -8.376E-02 |
| 3 | -1 | -1.1504E-01 | 3.4539E-01 | -4.2685E-01 | 5.0761E-02 | 4.8979E-01 | -5.7539E-01 | 2.0558E-01 |
| 4 | -4.2791 | -1.1533E-01 | 3.447E-01 | -3.9918E-01 | 1.8439E-02 | 5.4695E-01 | -6.3186E-01 | 2.2904E-01 |
| 5 | -17.097 | 3.9095E-02 | 1.3803E-02 | 1.5874E-01 | -5.9467E-01 | 9.8709E-01 | -7.8651E-01 | 2.4926E-01 |
| 6 | -6.7461 | -5.786E-02 | 1.5526E-02 | -4.6885E-02 | 7.011E-02 | -7.3563E-02 | 6.2634E-02 | -1.63E-02 |
| 7 | 5 | -5.7356E-02 | 1.3568E-02 | -2.1107E-02 | 1.5923E-02 | 1.1049E-03 | -6.317E-03 | 3.6581E-03 |
| 8 | -10 | -7.8166E-02 | 2.6402E-02 | -3.8313E-02 | 2.6813E-02 | -1.3576E-02 | 3.0677E-03 | -2.468E-04 |
| 9 | -7.8368 | -5.9078E-02 | -4.8141E-03 | 1.6513E-02 | -1.0143E-02 | 3.0472E-03 | -4.0138E-04 | 1.3082E-05 |
| 10 | -9.601 | 3.9021E-02 | -7.0588E-02 | 3.2168E-02 | -9.4543E-03 | 1.9013E-03 | -2.1747E-04 | 1.0215E-05 |
| 11 | -80.928 | 7.37E-02 | -6.811E-02 | 2.5533E-02 | -5.7394E-03 | 7.7092E-04 | -5.6229E-05 | 1.7051E-06 |
| 12 | -1.6396 | -1.8733E-01 | 6.3594E-02 | -1.2236E-02 | 1.5037E-03 | -1.1614E-04 | 5.1448E-06 | -1.0014E-07 |
| 13 | -4.7597 | -8.8876E-02 | 2.6878E-02 | -6.0829E-03 | 9.1147E-04 | -8.0814E-05 | 3.883E-06 | -7.8812E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.6 | mm | 0.0608 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -233.1 | mm | 1.86 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.64 | mm | 0.301 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.65 | mm | 0.117 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
