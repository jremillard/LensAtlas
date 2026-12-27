# Miniature camera lens, 5 elements, 3.76 mm, f/2.06

- lens: US9482844B2/embodiment-10
- source: US9482844B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.06
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.76 mm at f/2.06, with a half field of 37.4 degrees.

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
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.334 | air | stop |
| 2 | 1.402 | 0.633 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.563 | 0.03 | air | asphere |
| 4 | 11.047 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.563 | 0.349 | air | asphere |
| 6 | 18.373 | 0.26 | 1.639 / 23.5 | element 3, asphere |
| 7 | 14.878 | 0.336 | air | asphere |
| 8 | -4.568 | 0.643 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.29 | 0.569 | air | asphere |
| 10 | -21.039 | 0.322 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.496 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.2039 | 1.9047E-01 | -9.0453E-02 | 1.5325E-01 | -3.4586E-01 | 4.9613E-01 | -2.7585E-01 | 0 |
| 3 | 83.188 | -2.9674E-01 | 1.0468E+00 | -1.6318E+00 | 1.4468E+00 | -1.1081E+00 | 4.3784E-01 | 0 |
| 4 | -76.21 | -3.4885E-01 | 1.4228E+00 | -2.6638E+00 | 3.3134E+00 | -2.9818E+00 | 1.2262E+00 | 0 |
| 5 | -12.084 | -2.3087E-02 | 5.3438E-01 | -1.1724E+00 | 2.1108E+00 | -2.2345E+00 | 1.061E+00 | 0 |
| 6 | -93.234 | -2.613E-01 | 3.4606E-02 | 7.7821E-02 | -2.6496E-01 | 6.2434E-01 | -3.6078E-01 | 0 |
| 7 | -97.081 | -1.7829E-01 | -9.2419E-03 | 9.2797E-02 | -1.293E-01 | 2.0617E-01 | -9.41E-02 | 0 |
| 8 | 6.5162 | 2.2195E-02 | -1.7825E-02 | -1.8026E-02 | 7.5121E-02 | -5.3691E-02 | 1.4046E-02 | -1.1628E-03 |
| 9 | -6.1993 | -2.0718E-01 | 2.9375E-01 | -3.1188E-01 | 2.5013E-01 | -1.1487E-01 | 2.6579E-02 | -2.4417E-03 |
| 10 | -15.001 | -2.6035E-01 | 1.9659E-01 | -1.0158E-01 | 3.5846E-02 | -7.5778E-03 | 8.5433E-04 | -3.9516E-05 |
| 11 | -9.1931 | -1.3385E-01 | 7.7089E-02 | -3.2512E-02 | 8.6901E-03 | -1.4319E-03 | 1.3097E-04 | -4.9582E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -126.06 | mm | 1.01 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.55 | mm | 0.0204 | printed | TABLE-US-00027 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.39 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.992089). The patent means something else, or the number was misread.
