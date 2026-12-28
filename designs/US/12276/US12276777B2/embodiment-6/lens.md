# Wide-angle lens, 7 elements, 1.87 mm, f/2

- lens: US12276777B2/embodiment-6
- source: US12276777B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.87
- f_number: 2
- half_field_deg: 92.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Photographing module". It has 7 elements and 10 aspheric
surfaces. The focal length is 1.87 mm at f/2, with a half field of 92.4 degrees.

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
- Half field: 92.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.382 | 0.509 | 1.804 / 46.5 | element 1 |
| 2 | 2.412 | 1.648 | air |  |
| 3 | 5.133 | 0.586 | 1.544 / 56 | element 2, asphere |
| 4 | 1.573 | 0.708 | air | asphere |
| 5 | 3.653 | 1.521 | 1.904 / 31.3 | element 3 |
| 6 | -9.153 | 0.507 | air |  |
| 7 | infinity | 0.273 | air | stop |
| 8 | 23.346 | 0.99 | 1.544 / 56 | element 4, asphere |
| 9 | -1.742 | 0.071 | air | asphere |
| 10 | -8.288 | 0.452 | 1.671 / 19.2 | element 5, asphere |
| 11 | 2.045 | 0.207 | air | asphere |
| 12 | 14.787 | 1.413 | 1.544 / 56 | element 6, asphere |
| 13 | -4.453 | 0.536 | air | asphere |
| 14 | 2.215 | 1.434 | 1.544 / 56 | element 7, asphere |
| 15 | 5.571 | 0.429 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.932 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -12.531 | -5.3831E-03 | 3.6441E-04 | -4.228E-05 | -5.4258E-05 | 3.8618E-06 | 2.1416E-06 | -2.5238E-07 |
| 4 | -0.8492 | -1.6565E-02 | 2.8008E-03 | -1.4996E-03 | 2.9558E-04 | -1.5332E-04 | 7.3217E-05 | -9.7137E-06 |
| 8 | 30.847 | 1.2834E-02 | -5.3486E-03 | -5.8404E-03 | 6.2947E-03 | -7.4458E-03 | 4.5931E-03 | -3.2309E-03 |
| 9 | -9.2294 | -5.6633E-02 | 4.4697E-03 | 3.5393E-02 | -4.4525E-02 | 4.6027E-03 | 7.5659E-03 | -2.4811E-03 |
| 10 | -6.5156 | -9.7458E-02 | 8.3717E-03 | 3.2731E-02 | -3.3268E-02 | 5.9816E-03 | -2.2693E-03 | 1.4229E-03 |
| 11 | -12.353 | -3.7678E-02 | 1.8774E-02 | -4.3228E-03 | -6.3621E-05 | 1.5468E-04 | 1.356E-05 | -7.5174E-06 |
| 12 | 12.204 | 1.4242E-02 | -1.777E-02 | 7.7017E-03 | -1.3423E-03 | 5.0034E-05 | 1.7355E-05 | -2.0892E-06 |
| 13 | 2.3998 | -5.709E-02 | 2.4785E-02 | -6.3681E-03 | 7.7669E-04 | -7.8708E-06 | -3.629E-06 | 1.1174E-06 |
| 14 | -5.6703 | -1.4583E-02 | 2.507E-03 | -1.3996E-04 | 5.1529E-06 | -2.3571E-07 | -2.0582E-08 | 9.6054E-10 |
| 15 | -10.467 | -1.6373E-02 | 8.2056E-04 | 2.3741E-04 | -2.2449E-05 | -2.6735E-07 | 2.4476E-08 | 1.4301E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.87 | mm | 0.00748 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.41 | mm | 0.0353 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.38 | mm | 0.019 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.43 | mm | 0.0514 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.85 | mm | 0.0468 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element5` (calculated -2.40233): about 0.9% low for the printed index
  1.671/19.2; consistent with focal lengths computed at a longer-than-listed reference (near 546-555
  nm).
