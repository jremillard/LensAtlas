# Miniature camera lens, 6 elements, 3.62 mm, f/1.98

- lens: US9671588B2/embodiment-9
- source: US9671588B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 1.98
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.62 mm at f/1.98, with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.18 | air | stop |
| 2 | 1.747 | 0.26 | 1.633 / 23.4 | element 1, asphere |
| 3 | 1.419 | 0.117 | air | asphere |
| 4 | 2.225 | 0.622 | 1.544 / 55.9 | element 2, asphere |
| 5 | -4.663 | 0.088 | air | asphere |
| 6 | 4.938 | 0.25 | 1.633 / 23.4 | element 3, asphere |
| 7 | 2.289 | 0.306 | air | asphere |
| 8 | 5.05 | 0.325 | 1.583 / 30.2 | element 4, asphere |
| 9 | 3.549 | 0.389 | air | asphere |
| 10 | infinity | 0.729 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.157 | 0.053 | air | asphere |
| 12 | 1.924 | 0.449 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.733 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.5406 | -5.9518E-02 | 5.038E-03 | -2.9733E-03 | -1.3711E-02 | -4.7003E-06 | -4.8754E-07 | -3.8986E-08 |
| 3 | -1.4741 | -8.4009E-02 | 1.301E-04 | 1.3313E-02 | -2.4812E-02 | -1.8784E-06 | -1.2373E-06 | -2.5634E-08 |
| 4 | -6.9574 | 3.8285E-02 | -7.6756E-02 | 4.9236E-02 | -8.7498E-03 | -7.1207E-07 | 4.9004E-07 | -2.4542E-07 |
| 5 | -90 | -7.5145E-02 | -1.0269E-01 | 1.3593E-01 | -3.4919E-02 | 1.4858E-06 | 2.0374E-06 | 5.709E-07 |
| 6 | -77.354 | 1.0508E-01 | -4.1895E-01 | 4.4191E-01 | -1.8266E-01 | 2.0534E-02 | -3.296E-07 | -6.8212E-07 |
| 7 | 1.4291 | -2.5999E-02 | -1.4113E-01 | 1.2966E-01 | -4.2303E-02 | 8.0679E-04 | -1.5009E-04 | 4.555E-07 |
| 8 | -90 | -7.7485E-02 | -2.2953E-02 | 1.1669E-01 | -1.6451E-01 | 1.3794E-01 | -5.4488E-02 | 7.4997E-03 |
| 9 | -7.7593 | -1.4523E-01 | 2.172E-02 | 5.1752E-02 | -1.0054E-01 | 7.7829E-02 | -2.4154E-02 | 2.3888E-03 |
| 10 | 0 | 9.3359E-02 | -8.8561E-02 | 4.2159E-02 | -4.9625E-03 | -8.1567E-03 | 4.6838E-03 | -8.586E-04 |
| 11 | -5.9615 | -9.2801E-03 | 2.084E-02 | -1.7276E-02 | 2.2422E-02 | -1.1801E-02 | 2.4895E-03 | -1.8221E-04 |
| 12 | -0.46525 | -2.5153E-01 | 6.2415E-02 | -5.0257E-03 | 2.1098E-03 | -1.3193E-03 | 2.6217E-04 | -1.7122E-05 |
| 13 | -3.6454 | -1.1884E-01 | 5.1561E-02 | -1.6872E-02 | 3.8037E-03 | -5.5778E-04 | 4.6576E-05 | -1.6371E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.23 | mm | 0.138 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7 | mm | 0.056 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.24 | mm | 0.178 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
