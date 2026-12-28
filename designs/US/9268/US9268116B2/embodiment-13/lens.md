# Miniature camera lens, 6 elements, 3.65 mm, f/2.2

- lens: US9268116B2/embodiment-13
- source: US9268116B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.65
- f_number: 2.2
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 3.65 mm at f/2.2, with a
half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.439 | 0.509 | 1.544 / 55.9 | element 1, asphere |
| 3 | -184.176 | 0.07 | air | asphere |
| 4 | -5.787 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 9.232 | 0.265 | air | asphere |
| 6 | 6.15 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 7 | 4.895 | 0.175 | air | asphere |
| 8 | -4.806 | 0.413 | 1.544 / 55.9 | element 4, asphere |
| 9 | -4.643 | 0.05 | air | asphere |
| 10 | -5.27 | 0.55 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.219 | 0.48 | air | asphere |
| 12 | -7.143 | 0.395 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.441 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.352 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.3743 | 1.4173E-01 | -7.3483E-02 | 2.2287E-01 | -6.7861E-01 | 9.2136E-01 | -5.3258E-01 |
| 3 | -1 | -5.5698E-02 | 1.2438E-01 | -8.4381E-02 | -3.7733E-01 | 6.4476E-01 | -3.12E-01 |
| 4 | -20 | -1.3589E-02 | 1.7346E-01 | 2.086E-01 | -1.3172E+00 | 1.8736E+00 | -7.855E-01 |
| 5 | -1 | -3.5788E-02 | 1.8486E-01 | -1.5601E-01 | -8.6518E-02 | 1.8624E-01 | -5.1121E-02 |
| 6 | 3 | -4.0078E-01 | 7.8091E-02 | -3.6671E-01 | 6.9039E-01 | -3.7566E-01 | -4.0814E-03 |
| 7 | 2.2943 | -2.524E-01 | -2.2886E-02 | 8.1978E-02 | 8.4299E-02 | -1.7319E-02 | 4.0598E-03 |
| 8 | 2.4595 | -1.126E-02 | 1.8525E-02 | 8.927E-03 | -3.2943E-03 | 3.1531E-03 | -5.3819E-04 |
| 9 | -13.632 | -2.3674E-02 | -2.8692E-02 | -7.0414E-03 | 2.8289E-03 | 3.6722E-03 | 2.4826E-04 |
| 10 | 0 | 1.1043E-01 | -1.1658E-02 | -1.3161E-01 | 1.342E-01 | -6.3921E-02 | 1.2116E-02 |
| 11 | -5.063 | -3.4976E-02 | 1.6194E-01 | -1.1089E-01 | 3.2485E-02 | -4.5783E-03 | 2.2262E-04 |
| 12 | 2.5017 | -5.4414E-02 | -2.2776E-02 | 2.5637E-02 | -7.4561E-03 | 9.3837E-04 | -5.117E-05 |
| 13 | -7.4884 | -7.3307E-02 | 2.4826E-02 | -7.2027E-03 | 1.3626E-03 | -1.6517E-04 | 9.5239E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.65 | mm | 0.0146 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -40.67 | mm | 0.325 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 132.91 | mm | 1.06 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.21 | mm | 0.0177 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
