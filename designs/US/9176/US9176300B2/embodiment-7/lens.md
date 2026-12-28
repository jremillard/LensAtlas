# Wide-angle lens, 6 elements, 2.05 mm, f/1.85

- lens: US9176300B2/embodiment-7
- source: US9176300B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.05
- f_number: 1.85
- half_field_deg: 61.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 10 aspheric surfaces. The focal
length is 2.05 mm at f/1.85, with a half field of 61.5 degrees.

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
- Half field: 61.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.58 | 1.759 | 1.535 / 55.7 | element 1, asphere |
| 2 | 1.608 | 1.941 | air | asphere |
| 3 | -4.242 | 2.001 | 1.544 / 55.9 | element 2, asphere |
| 4 | -2.63 | 0.05 | air | asphere |
| 5 | infinity | 0.309 | air | stop |
| 6 | 4.729 | 1.387 | 1.497 / 81.3 | element 3, asphere |
| 7 | -2.886 | 0.812 | air | asphere |
| 8 | 89.9 | 0.5 | 1.839 / 23.9 | element 4, asphere |
| 9 | 2.857 | 2 | 1.497 / 81.3 | element 5 |
| 10 | 50.73 | 0.34 | air | asphere |
| 11 | 2.275 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 12 | 5.28 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 0.09 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -21.826 | -5.5431E-04 | 1.25E-04 | -5.6679E-06 | 1.1749E-07 | 0 | 0 |
| 2 | -1.0712 | 1.1645E-02 | 2.0705E-03 | 1.0359E-03 | -2.3032E-04 | 0 | 0 |
| 3 | 3.4914 | -1.5523E-02 | -2.9505E-03 | 2.279E-03 | -3.7717E-05 | 0 | 0 |
| 4 | -4.125 | -1.3489E-02 | 6.2242E-03 | -1.7722E-03 | 8.3496E-04 | 0 | 0 |
| 6 | 2.3988 | 4.6076E-03 | -2.8625E-03 | 7.0915E-04 | -1.3561E-04 | 0 | 0 |
| 7 | 0.78171 | -9.5407E-03 | 5.5956E-03 | -3.8724E-04 | 4.5411E-05 | 0 | 0 |
| 8 | -1 | -2.5E-02 | 4.1037E-03 | -9.7732E-04 | 7.8961E-05 | 0 | 0 |
| 10 | -90 | -5.9188E-02 | 1.2111E-02 | -1.2659E-03 | 6.0861E-05 | 0 | 0 |
| 11 | -8.9183 | 1.131E-01 | -6.284E-02 | 1.4194E-02 | -2.1945E-03 | 2.6745E-04 | -1.7561E-05 |
| 12 | 2.6442 | 1.3173E-01 | -7.2296E-02 | 1.5554E-02 | -1.7005E-03 | 8.867E-05 | -1.8619E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.05 | mm | 0.0082 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.85 | mm | 0.0708 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.84 | mm | 0.0307 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.53 | mm | 0.0282 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.14 | mm | 0.0571 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
