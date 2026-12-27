# Miniature camera lens, 5 elements, 4.08 mm, f/2.2

- lens: US9482844B2/embodiment-3
- source: US9482844B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.2
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.08 mm at f/2.2, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.273 | air | stop |
| 2 | 1.602 | 0.628 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.696 | 0.036 | air | asphere |
| 4 | 5.47 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.153 | 0.47 | air | asphere |
| 6 | -72.212 | 0.35 | 1.64 / 23.3 | element 3, asphere |
| 7 | 12.134 | 0.326 | air | asphere |
| 8 | -7.268 | 0.831 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.2 | 0.535 | air | asphere |
| 10 | -4.376 | 0.4 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.815 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -10.795 | 3.0436E-01 | -3.7124E-01 | 3.5791E-01 | -1.7598E-01 | 0 | 0 | 0 |
| 3 | -49.382 | -4.0451E-01 | 9.5307E-01 | -1.1982E+00 | 6.6358E-01 | -1.3442E-01 | 0 | 0 |
| 4 | -90 | -3.8179E-01 | 1.0216E+00 | -1.0146E+00 | 1.1342E-01 | 4.3467E-01 | -1.8047E-01 | 0 |
| 5 | 1.2278 | -9.6783E-02 | 2.9744E-01 | -1.059E-01 | -1.9943E-01 | 1.8942E-01 | 0 | 0 |
| 6 | -90 | -1.8764E-01 | -1.9189E-02 | 1.8796E-01 | -3.592E-01 | 3.5478E-01 | -1.4651E-01 | 0 |
| 7 | -41.536 | -1.4437E-01 | 2.7602E-02 | -2.7112E-03 | 6.9894E-03 | 7.1288E-11 | 0 | 0 |
| 8 | 8.1089 | -9.3816E-03 | 3.5832E-03 | -1.3016E-02 | 1.499E-02 | -5.3479E-03 | 6.1576E-04 | 0 |
| 9 | -2.1782 | 2.7044E-02 | -3.2901E-02 | 2.5862E-02 | -6.5797E-03 | 5.2052E-04 | -5.7324E-06 | 0 |
| 10 | -0.65288 | 2.408E-03 | -1.496E-02 | 8.3843E-03 | -1.7114E-03 | 1.5899E-04 | 2.1958E-07 | 1.1451E-08 |
| 11 | -9.6482 | -3.6216E-02 | 8.7673E-03 | -1.9865E-03 | 2.7276E-04 | -1.7267E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.12 | mm | 0.097 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -16.21 | mm | 0.13 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.27 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.13105). The patent means something else, or the number was misread.
