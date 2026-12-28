# Miniature camera lens, 6 elements, 2.94 mm, f/2.01

- lens: US11619804B2/embodiment-7
- source: US11619804B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.01
- half_field_deg: 44.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.94 mm at f/2.01, with a half field of 44.9 degrees.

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
- Half field: 44.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.743 | 0.323 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.739 | -0.009 | air | asphere |
| 3 | infinity | 0.132 | air | stop |
| 4 | 1.693 | 0.261 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.47 | 0.181 | air | asphere |
| 6 | infinity | 0.052 | air |  |
| 7 | 6.099 | 0.72 | 1.544 / 55.9 | element 3, asphere |
| 8 | -2.104 | 0.34 | air | asphere |
| 9 | -0.959 | 0.32 | 1.66 / 20.4 | element 4, asphere |
| 10 | -1.744 | 0.05 | air | asphere |
| 11 | 2.62 | 0.527 | 1.544 / 55.9 | element 5, asphere |
| 12 | -4.057 | 0.111 | air | asphere |
| 13 | 1.159 | 0.37 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.702 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.76 | -4.1436E-02 | 6.5771E-02 | -2.3032E-01 | 4.0253E-01 | -3.9406E-01 | 1.439E-01 | 0 |
| 2 | -12.693 | -2.3352E-01 | 6.3312E-01 | -1.1293E+00 | 1.1088E+00 | -6.2914E-01 | 1.7231E-01 | 0 |
| 4 | -25.872 | 1.5931E-01 | -1.0007E+00 | 3.0231E+00 | -5.7181E+00 | 5.7296E+00 | -2.4774E+00 | 0 |
| 5 | -6.3648 | -1.1774E-01 | 8.5513E-02 | 4.8272E-03 | -3.62E-01 | 4.3471E-01 | -1.6472E-01 | 0 |
| 7 | -90 | -3.116E-02 | 6.8716E-02 | -7.0323E-01 | 1.9578E+00 | -3.0766E+00 | 2.4878E+00 | -7.6749E-01 |
| 8 | -1.9967 | -1.2317E-01 | 4.8205E-02 | -1.3099E-01 | 1.6307E-03 | 2.8862E-01 | -3.1955E-01 | 1.0858E-01 |
| 9 | -1.4583 | -1.9987E-02 | 4.2196E-01 | -1.1488E+00 | 1.9259E+00 | -1.6876E+00 | 7.3688E-01 | -1.2956E-01 |
| 10 | -2.0303 | -1.5176E-01 | 3.6434E-01 | -5.8394E-01 | 7.0184E-01 | -4.5169E-01 | 1.4294E-01 | -1.7811E-02 |
| 11 | -0.56672 | 1.0873E-01 | -1.3459E-01 | 7.0373E-03 | 3.5036E-02 | -1.8925E-02 | 3.6745E-03 | -2.0879E-04 |
| 12 | -1.8519 | 6.0108E-01 | -6.2028E-01 | 3.423E-01 | -1.1689E-01 | 2.4275E-02 | -2.7848E-03 | 1.3433E-04 |
| 13 | -3.0377 | -1.5506E-01 | -2.202E-02 | 4.5007E-02 | -1.5852E-02 | 2.667E-03 | -2.2793E-04 | 8.0061E-06 |
| 14 | -3.1376 | -1.3947E-01 | 3.5917E-02 | -1.6589E-03 | -1.3834E-03 | 3.8293E-04 | -4.2602E-05 | 1.7773E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.59 | mm | 0.0767 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -31.79 | mm | 0.254 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
