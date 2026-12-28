# Miniature camera lens, 5 elements, 9.26 mm, f/2.7

- lens: US10379322B2/embodiment-12
- source: US10379322B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.26
- f_number: 2.7
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.26 mm at f/2.7, with a half field of 15.5 degrees.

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
- Half field: 15.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.2 | 1.517 / 64.2 |  |
| 2 | infinity | 0.8 | air |  |
| 3 | 2.813 | 1.37 | 1.545 / 56.1 | element 1, asphere |
| 4 | -34.427 | 0.046 | air | asphere |
| 5 | infinity | 0.141 | air | stop |
| 6 | -7.228 | 0.271 | 1.614 / 26 | element 2, asphere |
| 7 | 3.558 | 0.257 | air | asphere |
| 8 | 8.247 | 1.016 | 1.671 / 19.3 | element 3, asphere |
| 9 | -6.286 | 0.04 | air | asphere |
| 10 | -10.038 | 0.393 | 1.544 / 56 | element 4, asphere |
| 11 | -2.354 | 0.04 | air | asphere |
| 12 | 4.684 | 0.444 | 1.614 / 26 | element 5, asphere |
| 13 | 1.435 | 0.6 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 5.2 | 1.517 / 64.2 |  |
| 17 | infinity | 1.017 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.57851 | 1.5197E-03 | 3.8647E-03 | -3.4947E-03 | 1.2769E-03 | -1.9132E-04 | 0 | 0 |
| 4 | 46.106 | 4.1123E-03 | -3.5554E-04 | 2.8757E-03 | -1.6895E-03 | 1.9668E-04 | 0 | 0 |
| 6 | -99 | -1.1046E-01 | 1.3995E-01 | -8.1721E-02 | 2.6987E-02 | -4.7326E-03 | 3.4313E-04 | 0 |
| 7 | -11.765 | -1.2735E-01 | 1.2807E-01 | -5.3415E-02 | 5.9384E-03 | 3.0098E-03 | -1.0884E-03 | 1.0186E-04 |
| 8 | -10.929 | -5.1856E-02 | -5.343E-04 | 2.4522E-02 | -1.6235E-02 | 4.2871E-03 | -5.5731E-04 | 2.7584E-05 |
| 9 | -34.73 | 4.5633E-02 | -1.2257E-01 | 1.2529E-01 | -6.7737E-02 | 2.0559E-02 | -3.4189E-03 | 2.4041E-04 |
| 10 | 37.1 | 7.004E-02 | -1.4223E-01 | 1.4298E-01 | -6.8396E-02 | 1.715E-02 | -2.2941E-03 | 1.4563E-04 |
| 11 | -20.435 | 3.0202E-02 | -8.2264E-02 | 1.0514E-01 | -6.178E-02 | 1.92E-02 | -3.2068E-03 | 2.3366E-04 |
| 12 | -3.8473 | 4.2433E-02 | -1.8011E-01 | 2.2502E-01 | -1.5497E-01 | 5.9089E-02 | -1.1684E-02 | 9.2082E-04 |
| 13 | -7.2034 | 5.7077E-02 | -1.3281E-01 | 1.4895E-01 | -1.0334E-01 | 4.2215E-02 | -9.2182E-03 | 8.2352E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.26 | mm | 0.037 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.55 | mm | 0.0444 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.55 | mm | 0.0284 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
