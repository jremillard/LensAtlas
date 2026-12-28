# Miniature camera lens, 5 elements, 3.34 mm, f/2

- lens: US9207435B2/embodiment-2
- source: US9207435B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system,
imaging device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length is
3.34 mm at f/2, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.272 | air | stop |
| 2 | 1.323 | 0.505 | 1.544 / 55.9 | element 1, asphere |
| 3 | 8.752 | 0.069 | air | asphere |
| 4 | -36.685 | 0.207 | 1.65 / 21.4 | element 2, asphere |
| 5 | 5.057 | 0.334 | air | asphere |
| 6 | 9.479 | 0.319 | 1.544 / 55.9 | element 3, asphere |
| 7 | 97.044 | 0.494 | air | asphere |
| 8 | 99.149 | 0.365 | 1.65 / 21.4 | element 4, asphere |
| 9 | 9.841 | 0.1 | air | asphere |
| 10 | 1.796 | 0.935 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.324 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.012278 | -2.3249E-02 | 1.189E-01 | -3.8123E-01 | 5.255E-01 | -4.0021E-01 | 5.5307E-03 | 0 |
| 3 | -1 | -6.7598E-02 | -2.6739E-01 | 1.1688E+00 | -2.2619E+00 | 2.002E+00 | -6.9293E-01 | 0 |
| 4 | 3.9434 | -7.0414E-02 | 5.5379E-02 | 7.5061E-01 | -1.8221E+00 | 1.9956E+00 | -7.4102E-01 | 0 |
| 5 | -7.0243 | 1.3522E-02 | 2.1564E-01 | -1.0965E-02 | 8.2631E-02 | -2.8567E-01 | 4.7316E-01 | 0 |
| 6 | 4.9145 | -1.6297E-01 | -2.3462E-01 | -1.205E-01 | 3.1392E+00 | -8.9885E+00 | 1.0316E+01 | -4.1666E+00 |
| 7 | -1 | -1.2037E-01 | -3.0435E-02 | -8.7496E-01 | 2.9962E+00 | -4.5265E+00 | 3.3185E+00 | -9.0979E-01 |
| 8 | -1 | 3.5376E-01 | -7.3442E-01 | 7.8973E-01 | -6.0282E-01 | 2.6201E-01 | -6.0729E-02 | 6.8869E-03 |
| 9 | -1 | 1.3602E-01 | -2.0133E-01 | 1.1783E-01 | -5.8386E-02 | 2.0957E-02 | -4.172E-03 | 3.3653E-04 |
| 10 | -1.6052 | -3.9726E-01 | 2.5479E-01 | -1.01E-01 | 2.6111E-02 | -4.1722E-03 | 3.7605E-04 | -1.5041E-05 |
| 11 | -3.4721 | -1.6768E-01 | 1.0858E-01 | -5.4354E-02 | 1.7591E-02 | -3.3643E-03 | 3.4123E-04 | -1.4034E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.83 | mm | 0.0546 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.28 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.84 | mm | 0.135 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -30.79 | mm | 0.246 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
