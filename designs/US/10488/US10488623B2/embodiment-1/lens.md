# Miniature camera lens, 7 elements, f/2

- lens: US10488623B2/embodiment-1
- source: US10488623B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 8 aspheric surfaces. The patent prints no focal length; the table gives 3.954 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 1.977.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.616 | 0.636 | 1.5435 / 56.09 | element 1, asphere |
| 2 | 4.383 | 0.085 | air | asphere |
| 3 | 4.219 | 0.196 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 2.793 | 0.212 | air | asphere |
| 5 | 7.664 | 0.243 | 1.5435 / 56.09 | element 3, asphere |
| 6 | -12.326 | 0.079 | air | asphere |
| 7 | -9.288 | 0.557 | 1.8236 / 56.09 | element 4, asphere |
| 8 | -9.062 | 0.3 | air | asphere |
| 9 | 4.035 | 0.286 | 1.6355 / 23.97 | element 5 |
| 10 | 4.272 | 0.216 | air |  |
| 11 | -10.25 | 0.17 | 1.847 / 56.09 | element 6 |
| 12 | -3.562 | 0.496 | air |  |
| 13 | -7.178071571 | 0.295 | 1.5348 / 55.72 | element 7 |
| 14 | 1.803667597 | 0.3 | air |  |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.32793 | -1.8805E-03 | 3.8838E-02 | -9.523E-02 | 1.7241E-01 | -1.763E-01 | 9.6983E-02 | -2.2008E-02 |
| 2 | 12.495 | -1.4775E-01 | 1.3133E-01 | -1.0951E-02 | -1.8641E-01 | 2.253E-01 | -1.1599E-01 | 2.0105E-02 |
| 3 | 13.924 | -2.5384E-01 | 2.4581E-01 | -3.3413E-02 | -2.9937E-01 | 3.0946E-01 | -1.0419E-01 | -2.236E-03 |
| 4 | 6.8725 | -1.6186E-01 | 1.4051E-01 | -3.305E-02 | -5.4738E-02 | -3.5763E-01 | 6.4996E-01 | -3.2521E-01 |
| 5 | 52.241 | -6.6213E-02 | -2.4761E-02 | 3.1087E-01 | -1.387E+00 | 2.5138E+00 | -2.2095E+00 | 7.7982E-01 |
| 6 | 0 | -3.2121E-02 | -2.8589E-02 | -7.7874E-05 | 3.3469E-03 | -1.521E-03 | 1.5894E-03 | 2.8286E-03 |
| 7 | 0 | -1.6325E-02 | -1.9405E-03 | -9.7308E-04 | 7.1781E-04 | -1.1756E-03 | -4.3459E-04 | 1.2917E-03 |
| 8 | -63.078 | -9.6519E-02 | 1.2003E-01 | -1.505E-01 | 7.1522E-03 | 1.6552E+00 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.36 | mm | 0.079 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Focal length: 3.954 mm follows from the table. The entrance pupil is this divided by the printed
  F-number, 2.
