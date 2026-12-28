# Miniature camera lens, 6 elements, 4.14 mm, f/2.23

- lens: US9235032B1/embodiment-5
- source: US9235032B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2.23
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.14 mm at f/2.23, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.235 | air | stop |
| 2 | 1.809 | 0.839 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.537 | 0.05 | air | asphere |
| 4 | -42.785 | 0.26 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.354 | 0.342 | air | asphere |
| 6 | -73.766 | 0.829 | 1.53 / 55.8 | element 3, asphere |
| 7 | -14.593 | 0.175 | air | asphere |
| 8 | -2.414 | 0.511 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.222 | 0.05 | air | asphere |
| 10 | 7.824 | 0.26 | 1.64 / 23.3 | element 5, asphere |
| 11 | 4.253 | 0.272 | air | asphere |
| 12 | -118.835 | 0.723 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.841 | 0.453 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5488 | 7.1989E-02 | -2.2511E-02 | 5.807E-03 | -3.4771E-03 | 2.1132E-04 | -5.9268E-03 | 0 |
| 3 | -4.0444 | 2.0567E-02 | 5.1585E-02 | -1.7113E-01 | 7.784E-02 | -4.4298E-03 | 0 | 0 |
| 4 | -10 | -6.8854E-03 | 2.0938E-01 | -5.3921E-01 | 7.73E-01 | -8.0819E-01 | 4.9786E-01 | -1.2E-01 |
| 5 | -15 | 2.3723E-03 | 1.434E-01 | -1.9159E-01 | 1.2043E-01 | 2.0081E-02 | -8.1147E-02 | 4.12E-02 |
| 6 | 3 | -9.808E-02 | 1.9041E-02 | -4.3038E-02 | 5.1752E-02 | -4.3521E-02 | 1.5859E-02 | 0 |
| 7 | 1.4378 | -9.4281E-02 | 1.6818E-02 | -2.0597E-02 | 9.1846E-03 | 1.5838E-04 | 3.7573E-05 | 0 |
| 8 | 1.8025 | -2.3069E-02 | 7.7788E-03 | 2.9716E-02 | -6.6924E-03 | -5.315E-04 | 2.2012E-05 | 0 |
| 9 | -0.69551 | 1.0915E-01 | -8.9607E-02 | 8.6633E-02 | -2.7585E-02 | 2.4277E-03 | -5.4067E-06 | 0 |
| 10 | 1.098 | -4.1464E-02 | -1.7316E-03 | -1.7038E-03 | -7.4289E-05 | -3.614E-05 | -1.0373E-05 | 0 |
| 11 | -100 | -2.1031E-02 | -6.65E-03 | 8.2902E-04 | -1.4987E-04 | -1.9954E-05 | 5.3636E-06 | 0 |
| 12 | -10 | -1.382E-01 | 7.7711E-02 | -3.9099E-02 | 1.3964E-02 | -2.7409E-03 | 2.5547E-04 | -9.2079E-06 |
| 13 | -5.5046 | -8.1066E-02 | 4.507E-02 | -1.9842E-02 | 6.0424E-03 | -1.2223E-03 | 1.5356E-04 | -1.0726E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 3.1458E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.16 | mm | 0.273 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.02 | mm | 0.0322 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.99 | mm | 0.12 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.38 | mm | 0.027 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
