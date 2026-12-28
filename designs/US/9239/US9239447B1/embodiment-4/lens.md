# Miniature camera lens, 6 elements, 3.25 mm, f/2.5

- lens: US9239447B1/embodiment-4
- source: US9239447B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.5
- half_field_deg: 43.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.25 mm at f/2.5, with a half field of 43.6 degrees.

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
- Half field: 43.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.958 | 0.307 | 1.544 / 55.9 | element 1, asphere |
| 2 | 6.386 | 0.019 | air | asphere |
| 3 | infinity | 0.357 | air | stop |
| 4 | -31.534 | 0.543 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.254 | 0.328 | air | asphere |
| 6 | -1.011 | 0.22 | 1.65 / 21.5 | element 3, asphere |
| 7 | -2.039 | 0.079 | air | asphere |
| 8 | -3.244 | 0.394 | 1.65 / 21.5 | element 4, asphere |
| 9 | -3.927 | 0.05 | air | asphere |
| 10 | 3.397 | 0.649 | 1.544 / 55.9 | element 5, asphere |
| 11 | 98.478 | 0.05 | air | asphere |
| 12 | 0.955 | 0.476 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.855 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0152 | -6.7306E-02 | 7.1965E-02 | -1.2089E+00 | 5.0922E+00 | -1.2444E+01 | 1.5073E+01 | -7.2726E+00 |
| 2 | -25.98 | -7.6339E-02 | -1.5721E-04 | -4.5073E-01 | 5.8998E-02 | 3.2538E+00 | -8.4582E+00 | 6.8855E+00 |
| 4 | -99 | -1.1747E-01 | -1.5372E-01 | 1.5794E-01 | -7.8969E-01 | 9.177E-01 | -6.7103E-01 | -2.1157E-09 |
| 5 | 4.394 | -1.3914E-01 | -1.588E-01 | 2.332E-01 | -2.2279E-01 | 9.8433E-02 | -1.6554E-02 | -1.2672E-02 |
| 6 | -0.46676 | -3.1798E-01 | 5.7627E-01 | -2.2446E+00 | 7.3496E+00 | -1.1578E+01 | 8.7089E+00 | -2.5453E+00 |
| 7 | 0.56162 | -6.2993E-03 | -2.3603E-01 | 5.9948E-01 | -6.0101E-01 | 3.0581E-01 | -9.6591E-02 | 2.0798E-02 |
| 8 | -53.234 | -1.7524E-02 | 9.7297E-02 | -2.9143E-01 | 2.4452E-01 | -8.1919E-02 | -2.6523E-02 | 1.9004E-02 |
| 9 | -17.959 | -7.7093E-02 | 1.872E-01 | -3.5569E-01 | 3.4683E-01 | -2.0305E-01 | 6.4264E-02 | -8.1084E-03 |
| 10 | -10.324 | 2.4329E-01 | -3.2859E-01 | 2.6657E-01 | -1.5338E-01 | 5.476E-02 | -1.0768E-02 | 8.8288E-04 |
| 11 | -98.495 | 2.5046E-01 | -1.8906E-01 | 7.8008E-02 | -2.3576E-02 | 5.3855E-03 | -7.6036E-04 | 4.5012E-05 |
| 12 | -1.4676 | -1.8382E-01 | 4.0079E-03 | 1.5013E-02 | -1.4389E-03 | -5.7787E-04 | 1.1737E-04 | -6.0728E-06 |
| 13 | -1.617 | -2.0556E-01 | 7.3032E-02 | -1.9724E-02 | 3.8671E-03 | -4.3938E-04 | 2.3446E-05 | -3.8793E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.37 | mm | 0.027 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -37.07 | mm | 0.297 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 23.12 | mm | 0.185 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
