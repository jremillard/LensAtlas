# Miniature camera lens, 6 elements, 3.02 mm

- lens: US9423594B2/example-3
- source: US9423594B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.6
- half_field_deg: 50.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 10 aspheric surfaces. The focal length is
3.02 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.7166 | 0.67 | 1.53385 / 53.84 | element 1 |
| 2 | -3.8349 | 0.07 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 2.621 | 0.97 | 1.53385 / 53.84 | element 2, asphere |
| 5 | -1.125 | 0.08 | air | asphere |
| 6 | -1.8767 | 0.3 | 1.629 / 19.8 | element 3, asphere |
| 7 | 60.9157 | 0.8 | air | asphere |
| 8 | -0.6715 | 0.41 | 1.548 / 53.84 | element 4, asphere |
| 9 | -0.8685 | 0.07 | air | asphere |
| 10 | 3.9769 | 0.77 | 1.551 / 53.84 | element 5, asphere |
| 11 | -2.073 | 0.07 | air | asphere |
| 12 | 19.5821 | 0.34 | 1.53385 / 53.84 | element 6, asphere |
| 13 | 1.3605 | 0.25 | air | asphere |
| 14 | infinity | 0.15 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 4 | -20.957556 | -2.5920047E-02 | 2.9773687E-01 | -5.2221891E-01 | 4.0748379E-01 | -1.4469672E-01 | -4.2420742E-01 | 7.2663949E-01 |
| 5 | -0.11915796 | 1.4778214E-01 | -4.1053978E-02 | 1.188935E-01 | -2.3017887E-01 | -1.0311942E-01 | 6.6425172E-02 | -9.8045218E-02 |
| 6 | -9.8495222 | 1.1450731E-01 | -2.0305869E-01 | 8.276191E-02 | -3.3764154E-01 | -1.4615697E-01 | 2.8528572E-01 | 1.5189444E-02 |
| 7 | 9.000009 | 1.6349517E-02 | -1.0608103E-01 | 4.3811531E-01 | -1.0207237E+00 | 8.9224466E-01 | -2.5407548E-01 | -2.748198E-02 |
| 8 | -0.910377399 | -1.3242345E-01 | 1.14583E+00 | -3.1230376E+00 | 5.0980481E+00 | -4.2054716E+00 | 1.2415609E+00 | 4.5559823E-01 |
| 9 | -1.27280858 | -2.1084972E-01 | 7.8566219E-01 | -1.7710866E+00 | 1.9872777E+00 | -9.7855045E-01 | -7.007145E-02 | 2.7013562E-01 |
| 10 | -1.99998383 | -1.7691266E-02 | -4.92163E-02 | -7.2062381E-03 | -1.9652959E-04 | 4.6079767E-04 | 4.1537979E-04 | -1.5381646E-04 |
| 11 | -0.21703589 | 4.8523491E-02 | 3.4897568E-03 | -3.4960944E-03 | -2.0125115E-03 | -6.9125878E-04 | -1.2223763E-04 | 1.2660387E-04 |
| 12 | -4.7941761 | 6.0588634E-02 | -5.1918587E-01 | 4.7604195E-01 | -1.3930436E-01 | -4.1251541E-02 | 4.2339494E-02 | -1.1335971E-02 |
| 13 | -10.1748545 | 9.1833095E-02 | -2.3649565E-01 | 1.2043924E-01 | 3.1305309E-02 | -6.0457937E-02 | 2.7311969E-02 | -5.6731053E-03 |

| surface | A10 |
|---|---|
| 4 | -4.1414775E-01 |
| 5 | 3.0328775E-01 |
| 6 | 1.4207717E-01 |
| 7 | 2.4295101E-03 |
| 8 | -3.051039E-01 |
| 9 | -6.3755146E-02 |
| 10 | -6.8841506E-04 |
| 11 | 2.3719937E-04 |
| 12 | 1.0358088E-03 |
| 13 | 4.5802899E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.03 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
