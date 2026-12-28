# Miniature camera lens, 5 elements, 7.13 mm, f/2.82

- lens: US9864165B2/embodiment-5
- source: US9864165B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.13
- f_number: 2.82
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 7.13 mm at f/2.82, with a half field of 19 degrees.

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
- Half field: 19.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.665 | 0.957 | 1.544 / 55.9 | element 1, asphere |
| 2 | -112.37 | 0.1 | air | asphere |
| 3 | infinity | -0.018 | air | stop |
| 4 | -118.385 | 0.313 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.66 | 0.671 | air | asphere |
| 6 | 6.926 | 0.424 | 1.639 / 23.5 | element 3, asphere |
| 7 | 105.471 | 0.596 | air | asphere |
| 8 | -6.127 | 0.3 | 1.544 / 55.9 | element 4, asphere |
| 9 | 146.368 | 1.163 | air | asphere |
| 10 | -2.485 | 0.535 | 1.535 / 55.7 | element 5, asphere |
| 11 | -6.508 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.641 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.1391 | 1.3136E-01 | -6.9842E-02 | 7.5535E-02 | -7.2737E-02 | 4.0547E-02 | -8.7919E-03 |
| 2 | -90 | -1.1634E-01 | 2.9697E-01 | -4.212E-01 | 4.2028E-01 | -2.3254E-01 | 4.9679E-02 |
| 4 | -90 | -1.6267E-01 | 5.2503E-01 | -8.3915E-01 | 9.493E-01 | -6.0646E-01 | 1.5252E-01 |
| 5 | 5.2125 | -8.0311E-02 | 2.7615E-01 | -3.1062E-01 | 2.8257E-01 | -1.338E-01 | -1.3059E-02 |
| 6 | 8.9897 | -6.491E-02 | 2.6779E-03 | 1.6944E-01 | -1.0712E-01 | 1.9231E-02 | 0 |
| 7 | -90 | -1.0014E-01 | 1.7965E-02 | 8.0595E-02 | 1.3346E-02 | -2.0164E-02 | 0 |
| 8 | 3.2314 | -8.2511E-02 | -1.6511E-01 | 2.5622E-01 | -4.0621E-02 | -6.7256E-02 | 2.4794E-02 |
| 9 | 90 | 5.158E-03 | -1.1917E-01 | 2.0478E-01 | -1.2247E-01 | 3.1964E-02 | -3.1277E-03 |
| 10 | 0.9368 | -2.305E-02 | 2.8865E-02 | -1.3078E-02 | 9.6413E-03 | -3.6377E-03 | 5.2187E-04 |
| 11 | 8.5844 | -7.6895E-02 | 3.5085E-02 | -1.1031E-02 | 2.9452E-03 | -5.1055E-04 | 3.3365E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.13 | mm | 0.0285 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.02 | mm | 0.0242 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.07 | mm | 0.0326 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.58 | mm | 0.0926 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.8 | mm | 0.0864 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.88 | mm | 0.063 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
