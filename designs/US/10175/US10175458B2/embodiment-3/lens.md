# Miniature camera lens, 5 elements, 8.55 mm, f/2.7

- lens: US10175458B2/embodiment-3
- source: US10175458B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.55
- f_number: 2.7
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.55 mm at f/2.7, with a half field of 16 degrees.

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
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.54 | air | stop |
| 2 | 2.43 | 1.344 | 1.545 / 56 | element 1, asphere |
| 3 | -6.906 | 0.162 | air | asphere |
| 4 | -2.896 | 0.351 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.239 | 0.076 | air | asphere |
| 6 | 1.669 | 0.668 | 1.66 / 20.4 | element 3, asphere |
| 7 | 5.199 | 0.172 | air | asphere |
| 8 | -3.184 | 0.438 | 1.66 / 20.4 | element 4, asphere |
| 9 | -3.172 | 0.196 | air | asphere |
| 10 | 2.641 | 0.404 | 1.544 / 56 | element 5, asphere |
| 11 | 2.283 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 3.83 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.14446 | -7.9008E-03 | 5.6835E-03 | -5.0124E-03 | 1.8402E-03 | -2.9723E-04 | 0 |
| 3 | -0.25604 | 3.0393E-02 | 5.4333E-02 | -1.0759E-01 | 7.5231E-02 | -2.4053E-02 | 2.8709E-03 |
| 4 | 0.92061 | 2.082E-01 | -1.5174E-01 | 3.6837E-02 | 1.9919E-02 | -1.3274E-02 | 2.0404E-03 |
| 5 | -0.88366 | 7.9153E-02 | -9.3916E-02 | 2.1895E-02 | 9.0233E-03 | -3.7631E-03 | -8.3323E-05 |
| 6 | -0.38295 | -1.207E-01 | 4.7096E-02 | -4.1864E-03 | -3.4208E-02 | 2.6753E-02 | -5.666E-03 |
| 7 | 11.936 | -4.7603E-02 | -2.9713E-02 | 1.2909E-01 | -1.5822E-01 | 8.4398E-02 | -1.5933E-02 |
| 8 | -0.072888 | 1.6359E-01 | -5.814E-02 | 7.2076E-02 | -1.0081E-01 | 6.4385E-02 | -1.4254E-02 |
| 9 | 1.4405 | 1.1773E-01 | 5.2588E-02 | -1.3323E-01 | 1.1007E-01 | -4.2973E-02 | 7.2849E-03 |
| 10 | -17.624 | -8.5657E-02 | 3.9521E-02 | -1.2038E-01 | 1.3073E-01 | -6.7454E-02 | 1.3853E-02 |
| 11 | -19.305 | -1.8888E-02 | -8.5908E-02 | 8.7693E-02 | -4.879E-02 | 1.4388E-02 | -1.7609E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.55 | mm | 0.0342 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.93 | mm | 0.0154 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 82.18 | mm | 0.657 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -51.42 | mm | 0.411 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
