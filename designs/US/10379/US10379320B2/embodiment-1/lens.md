# Miniature camera lens, 6 elements, 3.9 mm, f/1.8

- lens: US10379320B2/embodiment-1
- source: US10379320B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 1.8
- half_field_deg: 42.01
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.9 mm at f/1.8, with a half field of 42.01
degrees.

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
- Half field: 42.005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.175 | air | stop in the patent, stop |
| 2 | 2.497 | 0.698 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 6.125 | 0.054 | air | 2 in the patent, asphere |
| 4 | 6.141 | 0.54 | 1.7093 / 40.55 | 3 in the patent, element 2, asphere |
| 5 | -259.398 | 0.09 | air | 4 in the patent, asphere |
| 6 | -5.488 | 0.223 | 1.615 / 25.3 | 5 in the patent, element 3, asphere |
| 7 | -2.368 | 0.083 | air | 6 in the patent, asphere |
| 8 | -1.664 | 0.244 | 1.7375 / 22.04 | 7 in the patent, element 4, asphere |
| 9 | -7.536 | 0.117 | air | 8 in the patent, asphere |
| 10 | 4.937 | 0.869 | 1.544 / 56.2 | 9 in the patent, element 5, asphere |
| 11 | -1.931 | 0.842 | air | 10 in the patent, asphere |
| 12 | -2.917 | 0.538 | 1.526 / 53.1 | 11 in the patent, element 6, asphere |
| 13 | 3.021 | 0.439 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.306 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.0207 | -1.646056E-02 | -1.2674726E-02 | -9.80726E-04 | -2.0240384E-02 | 2.9245074E-02 | -1.7575019E-02 | 2.552021E-03 |
| 3 | 18.122 | -1.991009E-01 | 7.1158834E-02 | -2.5570349E-02 | 1.1611201E-02 | -1.286049E-03 | -2.439E-03 | -7.2197E-04 |
| 4 | 18.965 | -1.8427337E-01 | 3.8569179E-02 | 1.7161171E-02 | -2.0645403E-02 | 1.1871868E-02 | -1.0467822E-02 | 2.087435E-03 |
| 5 | 34865 | -9.7026227E-02 | -1.6840204E-01 | 1.6605816E-01 | -5.1821021E-02 | 3.396314E-03 | -7.60821E-04 | 3.70609E-04 |
| 6 | 8.7323 | -5.3955204E-02 | -1.7498629E-01 | 1.3478959E-01 | 3.565576E-03 | -9.592001E-03 | -3.233075E-03 | 1.095277E-03 |
| 7 | -2.363 | -2.1791866E-02 | -7.7556678E-02 | 8.5866327E-02 | -1.7559995E-02 | 2.620254E-03 | -2.114653E-03 | 3.63072E-04 |
| 8 | -0.21323 | -1.3031292E-02 | 5.7244231E-02 | 2.8164492E-02 | -1.3322967E-02 | -5.239532E-03 | 2.42E-03 | -1.18E-05 |
| 9 | -46.385 | -6.9280584E-02 | 8.4599384E-02 | -1.6241363E-02 | -6.35226E-04 | 9.77303E-04 | -1.69E-04 | -1.48E-05 |
| 10 | 8.3849 | -5.616846E-02 | 1.9342024E-02 | -2.2751754E-02 | 6.827053E-03 | -9.51E-04 | -1.96E-05 | 8.13E-05 |
| 11 | -0.061732 | 1.0130296E-01 | -3.1642931E-02 | 2.25449E-03 | -8.12E-05 | -2.67E-04 | 8.01E-05 | 2.68E-05 |
| 12 | -0.028668 | 3.1607571E-02 | -5.3405184E-02 | 2.3930005E-02 | -7.371467E-03 | 9.55773E-04 | 1.53E-04 | -3.76E-05 |
| 13 | -0.77922 | -4.8808515E-02 | 6.628397E-03 | -4.25119E-04 | -4.4E-05 | 1.12E-05 | -8.18E-07 | 1.88E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.005 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
