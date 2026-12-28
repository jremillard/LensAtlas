# Wide-angle lens, 5 elements, 1.08 mm, f/2

- lens: US11460679B2/example-2
- source: US11460679B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 2
- half_field_deg: 103.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 6 aspheric surfaces. The focal length is 1.08 mm at f/2, with a half field of 103.6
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
- Half field: 103.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3462 | 1.6207 | 1.773 / 49.61 | element 1 |
| 2 | 2.4061 | 2.4913 | air |  |
| 3 | 28 | 0.7 | 1.535 / 56.11 | element 2, asphere |
| 4 | 1.4819 | 0.7262 | air | asphere |
| 5 | 15 | 1.1366 | 1.923 / 20.87 | element 3 |
| 6 | -5.9976 | 0.9787 | air |  |
| 7 | infinity | 0.5262 | air | stop |
| 8 | 2.2216 | 1.542 | 1.535 / 56.11 | element 4, asphere |
| 9 | -1.0057 | 0.05 | air | asphere |
| 10 | -0.8951 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 11 | -1.683 | 0.2 | air | asphere |
| 12 | infinity | 0.61 | 1.517 / 64.17 |  |
| 13 | infinity | 1.9215 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -4.37841E-02 | 1.628357E-02 | -5.139827E-03 | 9.986164E-04 | -9.486833E-05 | 3.155069E-06 | 0 |
| 4 | 0 | -8.783401E-02 | 6.430488E-02 | -1.564028E-01 | 2.079809E-01 | -1.601155E-01 | 6.333459E-02 | -1.025275E-02 |
| 8 | 0 | -8.453853E-03 | 1.065343E-02 | -3.342274E-02 | 1.596764E-02 | -2.078143E-03 | 0 | 0 |
| 9 | -0.6 | 1.606601E-01 | 7.718018E-02 | -2.104236E-01 | 1.962282E-01 | -8.190882E-02 | 1.337786E-02 | 0 |
| 10 | -0.909139 | 1.678151E-01 | 4.734845E-02 | -1.23024E-01 | 1.229087E-01 | -5.413078E-02 | 8.37792E-03 | 0 |
| 11 | -0.6262823 | 8.206727E-02 | -8.19862E-03 | 4.982409E-02 | -5.150573E-02 | 3.906853E-02 | -1.612314E-02 | 2.368828E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
