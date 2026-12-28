# Wide-angle lens, 5 elements, 1.013 mm, f/2.8

- lens: US10067315B2/embodiment-4
- source: US10067315B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.013
- f_number: 2.8
- half_field_deg: 104.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 8 aspheric surfaces. The focal length is 1.013 mm at f/2.8, with a half field of 104.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 104.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.512 | 1.227 | 1.583 / 59.4 | element 1 |
| 2 | 4.074 | 2.196 | air |  |
| 3 | -9.877 | 1.131 | 1.535 / 55.7 | element 2, asphere |
| 4 | 1.164 | 0.359 | air | asphere |
| 5 | 1.81 | 1.26 | 1.636 / 23.9 | element 3, asphere |
| 6 | -10.125 | 0.454 | air | asphere |
| 7 | infinity | 0.419 | air | stop |
| 8 | 4.305 | 2.127 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.063 | 0.1 | air | asphere |
| 10 | 2.138 | 0.467 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.686 | 0.509 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -48.038 | -6.1938E-04 | -1.2647E-04 | -1.8048E-06 | 3.8228E-06 | -2.1427E-07 |
| 4 | -0.50968 | -5.6331E-02 | -2.1117E-02 | 6.1287E-04 | 1.8181E-04 | -4.0696E-04 |
| 5 | -0.055547 | 2.3674E-03 | -1.1668E-02 | -1.9075E-03 | 1.0866E-03 | -1.7308E-04 |
| 6 | -3.6371 | 6.7639E-02 | -1.0009E-01 | 1.2567E-01 | -8.024E-02 | 1.8096E-02 |
| 8 | -64.015 | 1.5483E-02 | 4.553E-03 | -4.1206E-03 | 2.2282E-04 | -6.2233E-05 |
| 9 | -1.254 | -1.3189E-02 | 4.9595E-03 | 6.9072E-04 | 4.1304E-04 | -6.2233E-05 |
| 10 | -13.71 | -2.034E-02 | -3.7299E-03 | -3.4246E-04 | -6.4514E-05 | 7.8409E-05 |
| 11 | -11.102 | 7.6055E-03 | 4.5033E-04 | -1.5931E-03 | -1.7098E-04 | 6.2233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0127 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Image height 2.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
