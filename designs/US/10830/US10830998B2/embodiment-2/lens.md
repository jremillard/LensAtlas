# Miniature camera lens, 5 elements, 3.59 mm, f/2.25

- lens: US10830998B2/embodiment-2
- source: US10830998B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.59
- f_number: 2.25
- half_field_deg: 38.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD from the patent "Imaging
lens and imaging device having the same". It has 5 elements and 9 aspheric surfaces. The focal
length is 3.59 mm at f/2.25, with a half field of 38.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 1.909 | 0.64 | 1.5439 / 56 | element 1, asphere |
| 3 | -17.178 | 0.096 | air | asphere |
| 4 | -1234.885 | 0.433 | 1.6613 / 20.4 | element 2, asphere |
| 5 | 3.8 | 0.555 | air | asphere |
| 6 | -32.592 | 1.128 | 1.5439 / 56 | element 3, asphere |
| 7 | -1.277 | 0.271 | air | asphere |
| 8 | 24.878 | 0.337 | 1.5346 / 56.2 | element 4, asphere |
| 9 | 2.199 | 0.327 | air | asphere |
| 10 | infinity | 0.26 | 1.5768 / 31.5 | element 5 |
| 11 | 2.36 | 0.684 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16909 | 2.4582E-03 | -1.9902E-03 | 3.5655E-03 | -2.9114E-03 | -3.5539E-03 | -1.5689E-03 | -2.8497E-04 |
| 3 | 0 | 4.7045E-04 | -4.7866E-05 | -1.3673E-03 | -4.2272E-03 | -3.1861E-03 | -2.3986E-03 | -7.4816E-04 |
| 4 | 0 | 5.9142E-03 | -1.0984E-02 | -1.138E-02 | 5.3527E-03 | 6.3483E-03 | 2.3215E-03 | 9.3307E-04 |
| 5 | 0.03327 | 5.2157E-03 | 9.0751E-03 | 4.5951E-03 | 3.7812E-03 | 8.7836E-04 | 1.0141E-03 | 1.074E-03 |
| 6 | 0 | -1.3461E-03 | 1.0079E-02 | -1.3413E-02 | -1.2548E-02 | 2.7495E-02 | -6.343E-03 | -6.8312E-03 |
| 7 | -4.184 | -2.0723E-02 | -8.0097E-03 | -8.2608E-03 | -7.844E-04 | 2.7268E-03 | 1.7983E-03 | 2.0885E-04 |
| 8 | 0 | -2.5126E-02 | 4.9559E-02 | -6.0616E-02 | -8.9624E-02 | 1.6237E-01 | -1.564E-01 | 9.633E-02 |
| 9 | -5.8712 | 5.5964E-03 | -4.456E-02 | -1.0753E-02 | 1.4661E-02 | -7.0281E-05 | -1.683E-03 | 3.7484E-05 |
| 11 | -16.426 | 4.185E-04 | -8.5726E-03 | -1.3588E-04 | 5.9024E-05 | 4.582E-05 | 1.1706E-05 | 1.1585E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 5.0797E-04 | -1.7694E-03 | -2.2005E-03 | -1.4489E-03 | -4.2926E-04 | -4.3161E-05 | 7.4864E-04 |
| 3 | -1.8956E-03 | -7.8294E-04 | -8.0358E-04 | 5.4767E-04 | -6.1838E-04 | -4.4931E-04 | -7.5199E-04 |
| 4 | 7.1041E-04 | 5.5292E-04 | 2.0838E-05 | -4.7883E-04 | 3.1267E-04 | -1.9151E-04 | 1.3373E-04 |
| 5 | 1.9127E-03 | 1.2776E-03 | 1.3078E-03 | 6.7691E-04 | 2.268E-04 | 1.2835E-04 | 5.9109E-05 |
| 6 | -6.2626E-04 | -2.745E-04 | -2.0831E-04 | 7.4088E-04 | 6.8243E-04 | 5.4046E-05 | -1.1874E-05 |
| 7 | 1.1942E-04 | -5.3544E-06 | -1.5098E-04 | 1.7578E-05 | 3.7472E-06 | -8.2175E-06 | -3.4846E-06 |
| 8 | -2.0394E-02 | -1.1113E-03 | -1.0269E-02 | 6.7703E-03 | 3.7073E-03 | -4.3302E-03 | 1.0537E-03 |
| 9 | 2.9573E-04 | -9.0236E-05 | -2.0476E-05 | 2.2436E-06 | -1.7081E-06 | 2.5324E-06 | -4.6543E-07 |
| 11 | 5.7919E-08 | 5.7664E-08 | -5.3798E-08 | -8.4409E-10 | -9.8245E-09 | 4.8365E-09 | -1.5859E-09 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | -2.6115E-05 | -2.1483E-04 | -2.3542E-04 | -1.0728E-04 |
| 5 | 5.0274E-05 | -1.2512E-04 | -2.864E-04 | -2.3064E-04 |
| 6 | 1.2161E-05 | -4.6237E-05 | -8.7838E-05 | 1.391E-05 |
| 7 | -5.4879E-07 | 2.1217E-06 | 9.3529E-07 | 1.503E-07 |
| 8 | -7.6074E-07 | 2.1807E-06 | -7.4429E-07 | -1.6898E-06 |
| 9 | 1.0967E-07 | -1.1638E-07 | 5.0613E-08 | -3.6105E-09 |
| 11 | -2.7325E-10 | -1.8294E-10 | -9.2526E-11 | -4.4117E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.59 | mm | 0.0144 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.09 | mm | 0.0327 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.85 deg | 2.946 | mm | 0.0589 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
