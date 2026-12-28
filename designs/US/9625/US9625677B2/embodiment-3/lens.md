# Wide-angle lens, 5 elements, 3.052 mm, f/1.6

- lens: US9625677B2/embodiment-3
- source: US9625677B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.052
- f_number: 1.6
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.052 mm at
f/1.6, with a half field of 50 degrees.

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
- Half field: 49.9996 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.20456 | 0.470389 | 1.565 / 58 | element 1, asphere |
| 2 | 5.53062 | 0.140163 | air | asphere |
| 3 | infinity | 0.320944 | air | stop |
| 4 | 14.2789 | 0.45038 | 1.565 / 58 | element 2, asphere |
| 5 | 11.27537 | 0.073618 | air | asphere |
| 6 | 6.24398 | 0.456628 | 1.514 / 56.8 | element 3, asphere |
| 7 | 5.43099 | 0.116674 | air | asphere |
| 8 | -27.5977 | 0.87878 | 1.565 / 54.5 | element 4, asphere |
| 9 | -1.17466 | 0.05 | air | asphere |
| 10 | 10.04847 | 0.936174 | 1.607 / 26.6 | element 5, asphere |
| 11 | 1.34848 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.247788 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -1.01823 | 4.0757E-03 | 4.69096E-02 | -5.45436E-02 | 2.82765E-02 | 3.62851E-03 | -6.42759E-03 |
| 2 | 12.064498 | 7.36094E-03 | -3.5703E-02 | 3.74589E-02 | 9.54053E-03 | -5.39304E-02 | 2.3377E-02 |
| 4 | -31.528658 | -7.1484E-02 | 3.39407E-02 | -1.20759E-01 | 3.78945E-02 | 2.79204E-02 | -5.5969E-02 |
| 5 | 20.647357 | -1.30006E-01 | -4.36069E-02 | -1.918E-02 | 6.37256E-03 | -7.87619E-03 | 3.44921E-03 |
| 6 | -50 | -1.76196E-01 | 1.85406E-02 | -7.24543E-02 | 9.41684E-03 | 5.94468E-02 | -2.40058E-02 |
| 7 | -50 | -7.31653E-02 | -1.88986E-02 | 1.40468E-02 | -1.83626E-03 | -1.89102E-03 | 7.72277E-05 |
| 8 | -50 | -3.18537E-02 | 1.53E-02 | -6.45873E-03 | -2.93333E-03 | 6.9847E-04 | 2.26555E-05 |
| 9 | -1.166205 | 4.98008E-02 | -1.88741E-02 | 3.49672E-03 | 5.76667E-04 | -2.09686E-04 | 2.08365E-05 |
| 10 | 28.658652 | -1.03763E-01 | 4.82113E-02 | -2.794E-02 | 1.68728E-03 | 2.96693E-03 | -6.82747E-04 |
| 11 | -6.385857 | -2.09274E-02 | 1.96098E-03 | -2.53652E-04 | 2.82539E-05 | -2.55444E-06 | 4.67639E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.0517 | mm | 0.0122 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.15291 | mm | 0.0492 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -99.9997 | mm | 0.8 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.13849 | mm | 0.0171 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.65709 | mm | 0.0213 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
