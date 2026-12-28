# Miniature camera lens, 6 elements, 7.56 mm, f/2.65

- lens: US10306031B2/embodiment-12
- source: US10306031B2
- example: Embodiment 12, TABLE-US-00032 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.56
- f_number: 2.65
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 7.56 mm at f/2.65, with a half field of 22.9 degrees.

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
- Half field: 22.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.635 | air | stop |
| 2 | 1.928 | 0.906 | 1.545 / 56.1 | element 1, asphere |
| 3 | 213.628 | 0.168 | air | asphere |
| 4 | -12.063 | 0.246 | 1.661 / 20.3 | element 2, asphere |
| 5 | 16.614 | 0.416 | air | asphere |
| 6 | infinity | 0.364 | air |  |
| 7 | 39.664 | 0.275 | 1.584 / 28.2 | element 3, asphere |
| 8 | 5.22 | 0.616 | air | asphere |
| 9 | 224.141 | 0.3 | 1.661 / 20.3 | element 4, asphere |
| 10 | -346.868 | 1.389 | air | asphere |
| 11 | -5.899 | 0.36 | 1.544 / 56 | element 5, asphere |
| 12 | 8.27 | 0.077 | air | asphere |
| 13 | 52.864 | 0.89 | 1.661 / 20.3 | element 6, asphere |
| 14 | -12.308 | 0.3 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.046019 | -6.985E-04 | 2.1416E-03 | -2.1973E-03 | 8.4095E-04 | 1.3087E-04 | 0 | 0 |
| 3 | -90 | 2.0423E-02 | -2.0233E-02 | 2.2709E-02 | -6.9097E-03 | -4.1535E-05 | 0 | 0 |
| 4 | 70.204 | 7.7446E-02 | -5.2001E-02 | 7.0308E-02 | -3.6449E-02 | 4.7826E-03 | 0 | 0 |
| 5 | -13.335 | 7.5445E-02 | -3.9695E-02 | 7.4275E-02 | -4.2329E-02 | 4.5589E-03 | 0 | 0 |
| 7 | -77.852 | 2.5105E-03 | 5.633E-02 | -1.4551E-02 | 1.2481E-02 | -8.903E-03 | 0 | 0 |
| 8 | -43.528 | 1.0645E-02 | 5.3601E-02 | -3.8008E-02 | 5.0859E-02 | -1.9838E-02 | 0 | 0 |
| 9 | 31.315 | -1.3987E-01 | -7.9017E-02 | 1.7673E-01 | -2.6363E-01 | 1.8483E-01 | -4.438E-02 | 0 |
| 10 | 64.202 | -1.0199E-01 | -3.3342E-02 | 6.9641E-02 | -7.421E-02 | 4.2139E-02 | -8.4376E-03 | 0 |
| 11 | -28.694 | -6.2443E-02 | 3.1143E-02 | -1.779E-02 | 5.2839E-03 | -6.9913E-04 | 3.4949E-05 | -1.2067E-07 |
| 12 | -15.957 | -3.2825E-02 | 1.1499E-02 | -6.8336E-03 | 2.1296E-03 | -3.6172E-04 | 3.1344E-05 | -1.0561E-06 |
| 13 | -77.183 | -6.5552E-03 | -9.0349E-03 | 4.6478E-03 | -9.5018E-04 | 1.0466E-04 | -6.1296E-06 | 1.4846E-07 |
| 14 | 0.010186 | -1.738E-02 | -2.422E-03 | 1.5165E-03 | -1.8594E-04 | 9.5197E-06 | -1.9837E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.56 | mm | 0.0302 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.51 | mm | 0.0841 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.32 | mm | 0.0826 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 206.17 | mm | 1.65 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.2 | mm | 0.122 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
