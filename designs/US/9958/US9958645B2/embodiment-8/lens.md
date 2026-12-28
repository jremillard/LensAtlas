# Miniature camera lens, 6 elements, 4.19 mm, f/2.32

- lens: US9958645B2/embodiment-8
- source: US9958645B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2.32
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.19 mm at f/2.32, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.244 | air | stop |
| 2 | 1.612 | 0.524 | 1.545 / 56.1 | element 1, asphere |
| 3 | infinity | 0.051 | air | asphere |
| 4 | 79.804 | 0.23 | 1.607 / 26.6 | element 2, asphere |
| 5 | 2.769 | 0.261 | air | asphere |
| 6 | 5.164 | 0.616 | 1.515 / 56.5 | element 3, asphere |
| 7 | 24.323 | 0.417 | air | asphere |
| 8 | -8.53 | 0.379 | 1.584 / 28.2 | element 4, asphere |
| 9 | -81.981 | 0.041 | air | asphere |
| 10 | 1.932 | 0.375 | 1.545 / 56.1 | element 5, asphere |
| 11 | 2.262 | 0.426 | air | asphere |
| 12 | 2.065 | 0.55 | 1.545 / 56.1 | element 6, asphere |
| 13 | 1.453 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.54166 | 6.6474E-03 | -6.9476E-03 | 5.9965E-02 | -2.5778E-01 | 3.1811E-01 | -1.8442E-01 | 0 |
| 3 | 0 | -2.1163E-01 | 6.7211E-01 | -1.3297E+00 | 1.4753E+00 | -9.8232E-01 | 2.6933E-01 | 0 |
| 4 | -90 | -3.2337E-01 | 1.2316E+00 | -2.5383E+00 | 3.2859E+00 | -2.4036E+00 | 7.5112E-01 | 0 |
| 5 | -2.0811 | -1.7944E-01 | 6.7263E-01 | -1.2739E+00 | 1.599E+00 | -1.004E+00 | 2.4064E-01 | 0 |
| 6 | -88.478 | -3.1311E-02 | -1.0219E-01 | 3.1884E-01 | -6.509E-01 | 7.0114E-01 | -2.5512E-01 | 0 |
| 7 | -62.566 | -5.1873E-02 | 1.7767E-02 | -5.9466E-02 | 5.1862E-02 | -1.8674E-02 | 2.9666E-03 | 6.0481E-03 |
| 8 | 14.891 | -1.1734E-02 | 6.9346E-02 | -1.3034E-01 | 1.0097E-01 | -5.6627E-02 | 1.3841E-02 | 0 |
| 9 | -6.9119 | -9.8917E-02 | 9.1908E-02 | -4.2539E-02 | 3.1634E-03 | 4.0377E-03 | -1.1861E-03 | 6.3469E-05 |
| 10 | -1.0381 | -6.5151E-02 | -3.7426E-02 | 1.847E-02 | -1.5252E-02 | 1.144E-02 | -3.7352E-03 | 4.2425E-04 |
| 11 | -15.711 | 1.4681E-01 | -1.7803E-01 | 9.3209E-02 | -3.0519E-02 | 6.3469E-03 | -7.7316E-04 | 4.188E-05 |
| 12 | -1.8053 | -2.8038E-01 | 1.4719E-01 | -5.7495E-02 | 1.5561E-02 | -2.5357E-03 | 2.221E-04 | -8.068E-06 |
| 13 | -1.2067 | -2.6333E-01 | 1.3841E-01 | -5.7254E-02 | 1.5001E-02 | -2.316E-03 | 1.9414E-04 | -6.8156E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.96 | mm | 0.0237 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.73 | mm | 0.0378 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.6 | mm | 0.101 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.32 | mm | 0.131 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.36 | mm | 0.139 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.17 | mm | 0.105 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
