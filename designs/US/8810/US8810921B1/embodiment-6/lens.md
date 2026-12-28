# Miniature camera lens, 5 elements, 3.38 mm, f/2.36

- lens: US8810921B1/embodiment-6
- source: US8810921B1
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.36
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.38 mm at f/2.36, with a half field
of 41.1 degrees.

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
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop |
| 2 | 1.929 | 0.296 | 1.514 / 56.8 | element 1, asphere |
| 3 | 2.521 | 0.077 | air | asphere |
| 4 | 2.708 | 0.379 | 1.544 / 55.9 | element 2, asphere |
| 5 | 28.533 | 0.293 | air | asphere |
| 6 | -6.29 | 0.337 | 1.633 / 23.4 | element 3, asphere |
| 7 | 7.126 | 0.133 | air | asphere |
| 8 | -7.577 | 0.843 | 1.514 / 56.8 | element 4, asphere |
| 9 | -1.253 | 0.592 | air | asphere |
| 10 | 1.269 | 0.4 | 1.514 / 56.8 | element 5, asphere |
| 11 | 0.742 | 0.8 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -7.5156 | 1.0697E-01 | 7.8741E-02 | -6.013E-01 | 1.5363E+00 | -2.1124E+00 | 1.5344E+00 | -5.5299E-01 |
| 3 | -10.693 | -3.2364E-02 | -6.1028E-02 | 3.131E-01 | -9.3382E-01 | 8.8371E-01 | -2.9896E-01 | -1.045E-01 |
| 4 | -7.5966 | -1.2205E-01 | -7.1201E-02 | 1.8983E-01 | -8.0438E-01 | 7.4656E-01 | -3.4389E-01 | 2.142E-01 |
| 5 | 43.846 | -1.8418E-01 | -8.777E-02 | 8.8923E-02 | -4.0714E-01 | 5.6477E-01 | -2.1888E-01 | 6.2591E-02 |
| 6 | 17.476 | -2.9925E-01 | -1.9139E-01 | 4.4511E-01 | -6.9838E-01 | 1.1314E+00 | -8.2452E-01 | 2.0061E-01 |
| 7 | -1 | -1.8561E-01 | 2.353E-01 | -5.3613E-01 | 7.1665E-01 | -4.5672E-01 | 1.1016E-01 | 6.7372E-04 |
| 8 | -20 | -3.1201E-02 | 3.8642E-01 | -9.1264E-01 | 1.0397E+00 | -6.3023E-01 | 1.9133E-01 | -2.1824E-02 |
| 9 | -1.2515 | -6.3087E-02 | 1.0839E-01 | -6.8973E-02 | 1.316E-02 | 1.7293E-02 | -8.8514E-03 | 1.2071E-03 |
| 10 | -7.5583 | -1.7158E-01 | 6.4047E-02 | -2.0203E-02 | 4.5454E-03 | -7.8965E-04 | 7.741E-05 | -2.8431E-06 |
| 11 | -3.1794 | -1.1868E-01 | 5.4197E-02 | -1.8574E-02 | 4.1171E-03 | -5.7695E-04 | 4.413E-05 | -1.3284E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 13.66 | mm | 0.109 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.69 | mm | 0.0375 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
