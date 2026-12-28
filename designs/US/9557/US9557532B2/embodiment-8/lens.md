# Miniature camera lens, 6 elements, 3.9 mm, f/2.1

- lens: US9557532B2/embodiment-8
- source: US9557532B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 2.1
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.9 mm at f/2.1, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.254 | air | stop |
| 2 | 1.722 | 0.497 | 1.535 / 55.7 | element 1, asphere |
| 3 | -18.671 | 0.03 | air | asphere |
| 4 | 2.848 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.538 | 0.372 | air | asphere |
| 6 | -16.696 | 0.329 | 1.544 / 55.9 | element 3, asphere |
| 7 | -36.436 | 0.091 | air | asphere |
| 8 | 3.603 | 0.271 | 1.544 / 55.9 | element 4, asphere |
| 9 | 14.592 | 0.408 | air | asphere |
| 10 | -1.239 | 0.262 | 1.64 / 23.3 | element 5, asphere |
| 11 | -1.439 | 0.15 | air | asphere |
| 12 | 1.8 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.378 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16336 | -2.4585E-04 | 7.907E-03 | -2.2649E-02 | -3.6442E-02 | 9.4447E-02 | -6.0384E-02 | 0 |
| 3 | -90 | -3.8698E-02 | 1.2527E-01 | -1.364E-01 | 2.22E-02 | 4.5977E-02 | -3.3085E-02 | 0 |
| 4 | -21.53 | -6.6054E-02 | 1.1286E-01 | 5.549E-03 | -1.2983E-01 | 5.0838E-02 | 1.5085E-02 | 0 |
| 5 | -4.3738 | -1.9218E-02 | 1.6914E-02 | 1.8424E-01 | -2.9126E-01 | 1.5108E-01 | -1.4103E-02 | 0 |
| 6 | -45.828 | -2.4224E-03 | -4.7136E-02 | 1.9554E-02 | 2.1194E-02 | 1.2735E-03 | 0 | 0 |
| 7 | 1 | -1.2018E-01 | -2.54E-02 | -1.7427E-03 | -1.5484E-02 | 2.6262E-03 | 0 | 0 |
| 8 | -39.928 | -1.0935E-01 | -3.5836E-02 | -3.2475E-02 | -2.6346E-02 | 2.2113E-02 | 6.3824E-02 | -6.7805E-02 |
| 9 | -59.565 | -6.1765E-02 | -3.4996E-02 | 1.8631E-02 | 1.6854E-02 | -6.4661E-03 | 2.2635E-04 | 0 |
| 10 | -8.4299 | -4.768E-02 | -3.4077E-02 | 9.3254E-02 | -4.6401E-02 | 4.9445E-03 | 2.0119E-03 | -1.594E-03 |
| 11 | -0.59782 | 9.5635E-02 | -4.0333E-02 | 3.1876E-02 | 8.9836E-03 | -5.4993E-03 | -4.0338E-03 | 1.4892E-03 |
| 12 | -17.581 | -1.7228E-01 | 9.3605E-02 | -6.5615E-02 | 3.8574E-02 | -1.2233E-02 | 1.9029E-03 | -1.1577E-04 |
| 13 | -6.9318 | -8.0022E-02 | 3.1328E-02 | -1.3933E-02 | 4.4505E-03 | -9.0614E-04 | 1.0233E-04 | -4.8145E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.55 | mm | 0.0444 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -56.97 | mm | 0.456 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.72 | mm | 0.0698 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -28.58 | mm | 0.229 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -32.49 | mm | 0.26 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
