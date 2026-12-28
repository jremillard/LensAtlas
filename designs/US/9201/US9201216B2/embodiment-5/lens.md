# Miniature camera lens, 6 elements, 3.95 mm, f/2.3

- lens: US9201216B2/embodiment-5
- source: US9201216B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.95
- f_number: 2.3
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.95 mm at f/2.3, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.815 | 0.324 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.312 | 0.21 | air | asphere |
| 3 | infinity | -0.165 | air | stop |
| 4 | 1.279 | 0.705 | 1.544 / 55.9 | element 2, asphere |
| 5 | -83.333 | 0.05 | air | asphere |
| 6 | -14.034 | 0.265 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.961 | 0.243 | air | asphere |
| 8 | 4.246 | 0.331 | 1.544 / 55.9 | element 4, asphere |
| 9 | 18.925 | 0.463 | air | asphere |
| 10 | -2.627 | 0.346 | 1.64 / 23.3 | element 5, asphere |
| 11 | -4.226 | 0.054 | air | asphere |
| 12 | 2.019 | 1.057 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.682 | 0.4 | air | asphere |
| 14 | infinity | 0.149 | 1.517 / 64.2 |  |
| 15 | infinity | 0.488 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.71338 | -4.5615E-02 | 3.1747E-02 | -5.8733E-02 | 6.3122E-02 | -3.4201E-02 | 6.685E-03 | 0 |
| 2 | -3.4978 | -6.0221E-02 | -2.1672E-02 | 3.5288E-02 | -1.3977E-02 | -4.6957E-03 | -3.0303E-03 | 0 |
| 4 | -2.2081 | -4.0713E-02 | 3.2269E-02 | -1.5851E-02 | -3.3801E-02 | 6.0074E-02 | -6.8581E-02 | 0 |
| 5 | 20 | -1.1204E-02 | 7.5034E-02 | -4.5518E-01 | 1.5169E-01 | 3.203E-01 | -1.9028E-01 | 0 |
| 6 | -90 | -4.6098E-02 | 6.7E-02 | -2.0294E-01 | -2.3419E-01 | 6.9624E-01 | -3.1813E-01 | 0 |
| 7 | -59.492 | -3.2625E-03 | 9.5013E-02 | -3.3364E-01 | 6.5015E-01 | -5.8346E-01 | 2.0805E-01 | 0 |
| 8 | 14.497 | -7.2181E-02 | -2.076E-01 | 4.573E-01 | -5.508E-01 | -6.6592E-02 | 5.405E-01 | -2.9813E-01 |
| 9 | -50 | 2.5804E-02 | -2.3297E-01 | 3.6894E-01 | -3.7628E-01 | 1.6139E-01 | -1.4838E-02 | 0 |
| 10 | -33.211 | 8.2418E-02 | -3.0554E-01 | 7.1652E-01 | -1.335E+00 | 1.4017E+00 | -7.7077E-01 | 1.6782E-01 |
| 11 | -1 | -1.3986E-01 | 4.2997E-01 | -6.8791E-01 | 5.9808E-01 | -2.9889E-01 | 7.7503E-02 | -7.8904E-03 |
| 12 | -35.748 | -1.4883E-01 | 4.6717E-02 | -7.9686E-03 | 4.8304E-04 | 1.9893E-04 | -1.0067E-05 | -5.8574E-06 |
| 13 | -5.4766 | -6.9004E-02 | 2.2272E-02 | -5.0533E-03 | 5.2868E-04 | -1.6539E-05 | -4.2936E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.27 | mm | 0.0902 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.32 | mm | 0.0186 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.98 | mm | 0.0798 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.86 | mm | 0.0949 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 175.83 | mm | 1.41 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
