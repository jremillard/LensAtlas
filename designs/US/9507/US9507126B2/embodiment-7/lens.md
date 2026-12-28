# Miniature camera lens, 6 elements, 4 mm, f/1.71

- lens: US9507126B2/embodiment-7
- source: US9507126B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4
- f_number: 1.71
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4 mm at f/1.71, with a half field of 36.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.452 | 0.537 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.734 | 0.188 | air | asphere |
| 3 | infinity | -0.138 | air | stop |
| 4 | 1.754 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.26 | 0.268 | air | asphere |
| 6 | 3.852 | 0.867 | 1.555 / 47.5 | element 3, asphere |
| 7 | -3.601 | 0.461 | air | asphere |
| 8 | -1.2 | 0.295 | 1.65 / 21.4 | element 4, asphere |
| 9 | -2.008 | 0.03 | air | asphere |
| 10 | 2.239 | 0.593 | 1.634 / 23.8 | element 5, asphere |
| 11 | 4.434 | 0.575 | air | asphere |
| 12 | 3.401 | 0.584 | 1.634 / 23.8 | element 6, asphere |
| 13 | 1.845 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.207 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.078 | 1.437E-02 | -2.9104E-02 | 2.7003E-02 | -1.8844E-02 | 6.4442E-03 | -9.0366E-04 | 0 |
| 2 | 20.038 | 6.7037E-02 | -1.0926E-01 | 8.3041E-02 | -3.8652E-02 | 9.2744E-03 | -9.7086E-04 | 0 |
| 4 | -13.555 | 1.3203E-01 | -3.4814E-01 | 3.328E-01 | -1.7877E-01 | 5.1405E-02 | -6.8829E-03 | 0 |
| 5 | -7.1014 | 1.4971E-01 | -3.4678E-01 | 3.5053E-01 | -2.0411E-01 | 6.5817E-02 | -9.0148E-03 | 0 |
| 6 | -90 | 1.2574E-01 | -2.1687E-01 | 2.0372E-01 | -1.3455E-01 | 4.8501E-02 | -6.5029E-03 | 0 |
| 7 | -32.121 | -1.3609E-01 | 9.7155E-02 | -1.1792E-01 | 9.4508E-02 | -4.656E-02 | 1.2717E-02 | -1.5192E-03 |
| 8 | -0.91421 | 1.5482E-01 | -2.1539E-01 | 1.8168E-01 | -8.6497E-02 | 2.0693E-02 | -1.8289E-03 | 0 |
| 9 | -9.3338 | -1.1284E-01 | 2.5685E-02 | 2.832E-04 | 1.1809E-03 | -3.0383E-03 | 8.4999E-04 | 0 |
| 10 | -4.4845 | -6.2616E-02 | 4.1581E-02 | -5.4782E-02 | 2.9312E-02 | -9.8357E-03 | 1.3817E-03 | 0 |
| 11 | -37.048 | 8.5093E-02 | -6.3026E-02 | 1.8953E-02 | -2.6372E-03 | 8.6619E-05 | 1.0055E-05 | 0 |
| 12 | 0.39434 | -1.5719E-01 | 3.6965E-02 | 1.333E-03 | -2.0212E-03 | 3.601E-04 | -3.6491E-05 | 2.2746E-06 |
| 13 | -0.53243 | -1.6989E-01 | 5.9004E-02 | -1.7816E-02 | 3.6653E-03 | -4.8759E-04 | 3.7404E-05 | -1.3372E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.37 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.46 | mm | 0.0517 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.44 | mm | 0.0595 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
