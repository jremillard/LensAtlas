# Wide-angle lens, 6 elements, 3.87 mm, f/2

- lens: US8908290B1/embodiment-2
- source: US8908290B1
- example: Embodiment 2, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2
- half_field_deg: 47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.87 mm at f/2, with a half field of 47 degrees.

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
- Half field: 47.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 3.487 | 0.255 | 1.632 / 23.4 | element 1, asphere |
| 3 | 2.949 | 0.147 | air | asphere |
| 4 | 1.869 | 0.356 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.397 | 0.176 | air | asphere |
| 6 | 3.706 | 0.809 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.417 | 0.486 | air | asphere |
| 8 | -0.928 | 0.467 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.238 | 0.05 | air | asphere |
| 10 | 2.036 | 1.538 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.352 | 0.099 | air | asphere |
| 12 | 1.375 | 0.359 | 1.607 / 26.6 | element 6, asphere |
| 13 | 0.95 | 0.8 | air | asphere |
| 14 | infinity | 0.375 | 1.517 / 64.2 |  |
| 15 | infinity | 0.435 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.4137 | -3.1992E-02 | 2.2143E-03 | 3.0714E-02 | -1.3239E-01 | 1.4023E-01 | -5.3363E-02 |
| 3 | -4.1975 | -1.022E-01 | 5.4128E-02 | -5.2579E-02 | -9.0412E-04 | 7.74E-03 | -1.7595E-03 |
| 4 | -3.8041 | -5.5054E-02 | 5.2899E-02 | -2.2095E-02 | -4.3465E-02 | 4.3289E-02 | -1.4604E-02 |
| 5 | -4.6939 | -2.354E-02 | 1.1852E-03 | 1.274E-02 | -2.4141E-02 | 1.2678E-02 | -2.7779E-03 |
| 6 | -0.02745 | -3.396E-02 | -9.5768E-03 | 1.2717E-02 | -2.433E-02 | 1.0971E-02 | -1.2536E-03 |
| 7 | 3.6247 | 3.5762E-03 | -2.3037E-02 | -9.5662E-03 | 2.1658E-02 | -1.3847E-02 | 2.8439E-03 |
| 8 | -1.5108 | 2.3931E-01 | -4.2108E-01 | 4.24E-01 | -2.2113E-01 | 5.8817E-02 | -6.3618E-03 |
| 9 | -1.8885 | 5.8079E-02 | -1.0435E-01 | 8.8102E-02 | -3.1489E-02 | 5.3666E-03 | -3.6618E-04 |
| 10 | -10.951 | -8.9732E-03 | 4.8719E-03 | -3.0079E-03 | 8.7102E-04 | -1.3138E-04 | 7.1031E-06 |
| 11 | -0.26475 | 4.4883E-02 | -1.0181E-02 | 3.8949E-05 | 3.5471E-04 | -5.5686E-05 | 2.5418E-06 |
| 12 | -3.6611 | -4.9741E-02 | -6.2306E-03 | 3.7954E-03 | -5.4785E-04 | 3.4242E-05 | -8.0818E-07 |
| 13 | -2.3829 | -6.336E-02 | 1.1908E-02 | -1.4815E-03 | 1.169E-04 | -4.9938E-06 | 8.4232E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
