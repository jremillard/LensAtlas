# Wide-angle lens, 5 elements, 1.37 mm, f/2.5

- lens: US9348115B1/embodiment-8
- source: US9348115B1
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.37
- f_number: 2.5
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic terminal". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.37 mm at f/2.5, with a half field of 75 degrees.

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
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.183 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.506 | 2.516 | air | asphere |
| 3 | 23.604 | 4.414 | 1.639 / 23.5 | element 2, asphere |
| 4 | 17.234 | 0.816 | air | asphere |
| 5 | infinity | -0.211 | air | stop |
| 6 | 1.25 | 1.15 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.403 | 0.327 | air | asphere |
| 8 | -0.859 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -7.98 | 0.05 | air | asphere |
| 10 | 1.665 | 0.571 | 1.544 / 55.9 | element 5, asphere |
| 11 | -33.726 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.7721 | 3.0376E-03 | -1.7662E-04 | -1.432E-05 | 2.3192E-06 | -1.3367E-07 | 3.7265E-09 | -4.2156E-11 |
| 2 | -0.93006 | 3.7209E-03 | -5.4847E-05 | 4.3292E-03 | -2.4181E-03 | 6.5442E-04 | -8.6434E-05 | 4.2923E-06 |
| 3 | 95.437 | -2.0457E-02 | 4.9152E-03 | -1.4071E-03 | 2.3149E-04 | -1.4721E-05 | 8.5132E-07 | -1.361E-07 |
| 4 | -35.026 | -4.3079E-02 | 4.0632E-02 | -1.6583E-02 | 8.5001E-03 | 0 | 0 | 0 |
| 6 | -7.2121 | 3.7445E-01 | -5.8594E-01 | 7.6072E-01 | -5.3227E-01 | -6.0902E-04 | 8.0315E-05 | -4.2517E-06 |
| 7 | -3.527 | -1.14E-01 | -3.8494E-01 | 2.1063E+00 | -6.4607E+00 | 1.0586E+01 | -9.1851E+00 | 3.3022E+00 |
| 8 | -3.896 | -3.8147E-01 | -1.149E-01 | 1.7575E+00 | -5.301E+00 | 7.066E+00 | -3.969E+00 | 7.7188E-01 |
| 9 | 28.71 | 5.4494E-02 | -5.5266E-01 | 2.311E+00 | -4.555E+00 | 4.8377E+00 | -2.6395E+00 | 6.1021E-01 |
| 10 | -8.0788 | -1.4628E-01 | 5.8053E-02 | 2.9482E-04 | -7.9882E-02 | 1.5458E-02 | 6.6471E-03 | -2.8916E-03 |
| 11 | -1 | 4.2309E-02 | -1.508E-01 | 1.0761E-01 | -4.1312E-02 | -3.7715E-03 | 5.3354E-03 | -9.4193E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.37 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.29 | mm | 0.0263 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -136.92 | mm | 1.1 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.53 | mm | 0.0122 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
