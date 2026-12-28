# Wide-angle lens, 6 elements, 3.9 mm, f/2.44

- lens: US9557534B1/embodiment-3
- source: US9557534B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.44
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.9 mm at f/2.44, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.464 | 0.493 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.901 | 1.706 | air | asphere |
| 3 | -11.414 | 1.544 | 1.535 / 55.7 | element 2, asphere |
| 4 | -4.309 | 0.144 | air | asphere |
| 5 | infinity | -0.094 | air | stop |
| 6 | 3.413 | 1.422 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.554 | 0.1 | air | asphere |
| 8 | -25.984 | 0.33 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.6 | 0.349 | air | asphere |
| 10 | 12.117 | 0.794 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.362 | 1.73 | air | asphere |
| 12 | -3.854 | 0.639 | 1.544 / 55.9 | element 6, asphere |
| 13 | 8.115 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.242 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.76 | -5.9821E-03 | -7.8636E-04 | 9.1469E-05 | -1.9732E-06 | 0 | 0 | 0 |
| 2 | -0.76013 | 3.1683E-03 | -7.2182E-04 | -1.0439E-05 | 9.6787E-05 | -3.1044E-05 | 0 | 0 |
| 3 | -74.048 | -1.807E-02 | 1.1318E-03 | -1.1745E-03 | 3.0767E-04 | -1.4062E-05 | 0 | 0 |
| 4 | -7.4648 | -1.5761E-02 | 4.1289E-03 | -5.0335E-04 | 1.7302E-04 | 9.0843E-05 | 0 | 0 |
| 6 | 1.983 | -7.4581E-03 | 1.8608E-03 | -4.8171E-03 | 2.8924E-03 | -9.173E-04 | 0 | 0 |
| 7 | -0.26676 | 2.6862E-02 | -2.6026E-02 | 1.2644E-02 | -3.8804E-03 | 4.7483E-04 | 0 | 0 |
| 8 | -71.058 | -6.3062E-02 | 4.4689E-02 | -3.716E-02 | 1.9139E-02 | -5.7209E-03 | 7.8196E-04 | 0 |
| 9 | -13.71 | 2.0877E-03 | 1.1185E-02 | -6.5974E-03 | 2.2347E-03 | -4.3328E-04 | 4.4802E-05 | 0 |
| 10 | -29.218 | -1.012E-02 | 2.9431E-03 | -1.3919E-03 | 1.0839E-03 | -2.708E-04 | 1.6499E-05 | 0 |
| 11 | 1.8561 | 3.3766E-03 | -3.674E-03 | 2.9088E-03 | -1.4387E-03 | 5.0653E-04 | -5.9141E-05 | 0 |
| 12 | 0.30014 | -2.0155E-02 | -1.7001E-03 | 2.5197E-03 | -8.0035E-04 | 1.5137E-04 | -1.4345E-05 | 5.1916E-07 |
| 13 | -57.462 | -3.3944E-03 | -3.5283E-03 | 1.2354E-03 | -2.395E-04 | 2.6069E-05 | -1.4947E-06 | 3.6019E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.71 | mm | 0.0697 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.03 | mm | 0.0962 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
