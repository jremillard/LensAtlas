# Camera lens, 5 elements, 11.3 mm, f/2.75

- lens: US10310230B2/embodiment-2
- source: US10310230B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.3
- f_number: 2.75
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 11.3 mm at f/2.75, with a half field of 14.2 degrees.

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
- Half field: 14.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.433 | air | stop |
| 2 | 3.484 | 2.09 | 1.545 / 56.1 | element 1, asphere |
| 3 | -9.022 | 0.277 | air | asphere |
| 4 | -3.373 | 0.23 | 1.614 / 26 | element 2, asphere |
| 5 | 11.635 | 0.845 | air | asphere |
| 6 | 3.649 | 0.421 | 1.614 / 26 | element 3, asphere |
| 7 | 5.62 | 0.082 | air | asphere |
| 8 | infinity | 0.05 | air |  |
| 9 | 6.247 | 2.15 | 1.661 / 20.3 | element 4, asphere |
| 10 | 7.356 | 0.79 | air | asphere |
| 11 | -10.086 | 0.409 | 1.566 / 37.4 | element 5, asphere |
| 12 | -47.592 | 1.26 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 2.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16091 | -1.0566E-03 | 7.2228E-04 | -3.7332E-04 | 6.1919E-05 | -5.7886E-06 | 0 | 0 |
| 3 | -4.3538 | 6.2591E-03 | 1.0033E-02 | -1.3271E-02 | 6.4992E-03 | -1.4776E-03 | 1.2849E-04 | 0 |
| 4 | -1.89 | 3.6587E-02 | -1.0173E-02 | 1.5192E-03 | 6.5961E-04 | 1.5008E-04 | -2.0562E-04 | 3.3825E-05 |
| 5 | 44.263 | -4.415E-03 | -1.1591E-02 | 1.7197E-02 | -9.9107E-03 | 3.8468E-03 | -8.8967E-04 | 8.1296E-05 |
| 6 | -10 | -4.607E-02 | 9.3247E-04 | 6.192E-03 | -1.657E-03 | 1.8526E-04 | -1.6584E-05 | 0 |
| 7 | -6.222 | -8.8893E-02 | 9.5148E-02 | -6.5328E-02 | 2.4433E-02 | -4.6175E-03 | 3.4234E-04 | 0 |
| 9 | 6.6419 | -4.3802E-02 | 8.2435E-02 | -6.3491E-02 | 2.4059E-02 | -4.6637E-03 | 3.6971E-04 | 0 |
| 10 | -0.99931 | -9.6079E-03 | 1.9819E-02 | -1.2289E-02 | 3.7715E-03 | -6.3941E-04 | 5.6632E-05 | 0 |
| 11 | -3.1881 | -7.6608E-02 | 3.4951E-02 | -1.3029E-02 | 1.8425E-03 | -6.6591E-05 | 0 | 0 |
| 12 | 50 | -5.781E-02 | 2.4175E-02 | -8.9003E-03 | 1.6801E-03 | -1.3293E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.24 | mm | 0.0339 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.68 | mm | 0.125 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.41 | mm | 0.283 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.7 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
