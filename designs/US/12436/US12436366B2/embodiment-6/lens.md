# Camera lens, 5 elements, 15.47 mm, f/3.52

- lens: US12436366B2/embodiment-6
- source: US12436366B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.47
- f_number: 3.52
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 15.47 mm at f/3.52, with a half field of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air |  |
| 2 | 5.0105 | 1.67 | 1.544 / 56 | element 1, asphere |
| 3 | -17.4954 | 0.04 | air | asphere |
| 4 | 57.2259 | 0.619 | 1.639 / 23.5 | element 2, asphere |
| 5 | 8.3475 | 0.149 | air | asphere |
| 6 | infinity | 0.177 | air | stop |
| 7 | -11.6466 | 0.488 | 1.566 / 37.4 | element 3, asphere |
| 8 | -43.4783 | 2.387 | air | asphere |
| 9 | -25.4505 | 0.508 | 1.686 / 18.4 | element 4, asphere |
| 10 | -21.5851 | -0.004 | air | asphere |
| 11 | infinity | 0.054 | air |  |
| 12 | 2.2146 | 0.613 | 1.566 / 37.4 | element 5, asphere |
| 13 | 2.0062 | 1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 7.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.533648 | -1.1928955E-03 | -2.4495396E-04 | 2.5796928E-05 | -4.2853972E-06 | 0 | 0 | 0 |
| 3 | 37.7287 | -2.0106744E-03 | 1.0927104E-03 | -5.8008631E-04 | 1.0242606E-04 | -5.9129825E-06 | 0 | 0 |
| 4 | -21.7902 | -3.0506612E-03 | 2.1188545E-03 | -1.2193044E-03 | 1.5760228E-04 | 1.881982E-06 | -1.0023691E-06 | 0 |
| 5 | 2.55903 | -5.2836549E-03 | 3.0679398E-03 | -1.926713E-03 | 1.4082419E-04 | 5.7495322E-05 | -7.5086155E-06 | 0 |
| 7 | 25.3289 | 1.4599143E-03 | 2.5618943E-03 | -1.8121549E-03 | 6.5756792E-04 | -9.6574887E-05 | 5.8847007E-06 | 0 |
| 8 | -90 | -2.7611056E-04 | -5.2243233E-04 | -4.3155019E-04 | 4.8671795E-04 | -1.139602E-04 | 8.2090475E-06 | 0 |
| 9 | -90 | 5.3344154E-02 | -3.9986746E-02 | 1.9832609E-02 | -8.2015678E-03 | 2.2336761E-03 | -3.5212159E-04 | 2.4091798E-05 |
| 10 | -88.2598 | 4.1011708E-02 | -3.3269181E-02 | 1.6495817E-02 | -6.8422481E-03 | 1.8706287E-03 | -2.8732988E-04 | 1.8761547E-05 |
| 12 | -2.97607 | -4.2968138E-02 | 7.2201242E-03 | 1.0051016E-03 | -1.5016149E-03 | 5.8444249E-04 | -1.0364774E-04 | 7.1688688E-06 |
| 13 | -5.58355 | -6.4794522E-03 | -6.2091018E-03 | 4.6316729E-03 | -1.8118617E-03 | 4.4404712E-04 | -6.1692135E-05 | 3.674744E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.47 | mm | 0.0619 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.38 | mm | 0.123 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.26 | mm | 0.226 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 196.63 | mm | 1.57 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 595.92 | mm | 4.77 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
