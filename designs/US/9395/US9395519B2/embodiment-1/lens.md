# Miniature camera lens, 6 elements, 4.81 mm, f/2.22

- lens: US9395519B2/embodiment-1
- source: US9395519B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.81
- f_number: 2.22
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.81 mm at f/2.22, with a half field of 37.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.196 | 0.397 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.778 | 0.088 | air | asphere |
| 3 | infinity | 0.018 | air | stop |
| 4 | 2.376 | 0.509 | 1.544 / 55.9 | element 2, asphere |
| 5 | -11.441 | 0.051 | air | asphere |
| 6 | 25.261 | 0.3 | 1.844 / 24.8 | element 3, asphere |
| 7 | 3.461 | 0.499 | air | asphere |
| 8 | -23.083 | 0.43 | 1.634 / 23.8 | element 4, asphere |
| 9 | -114.78 | 0.589 | air | asphere |
| 10 | 4.879 | 0.952 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.529 | 0.225 | air | asphere |
| 12 | -4.003 | 0.451 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.336 | 0.75 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.401 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.4832 | -2.5293E-02 | 4.0536E-03 | -1.6158E-02 | 4.016E-03 | 1.6293E-06 | -3.3851E-10 | -2.8676E-11 |
| 2 | -7.7152 | -1.117E-01 | 1.6113E-02 | 1.5387E-02 | 6.214E-04 | -3.0737E-03 | 1.1045E-10 | 7.7362E-12 |
| 4 | -10.903 | -4.5821E-02 | -1.0036E-01 | 1.4642E-01 | -5.4444E-02 | 6.0031E-04 | 7.8686E-11 | 6.0603E-12 |
| 5 | -87.367 | -9.7909E-02 | 1.2639E-01 | -1.1837E-01 | 4.5895E-02 | -7.6088E-03 | -1.5643E-10 | -1.2089E-11 |
| 6 | -90 | -4.7122E-02 | 1.8346E-01 | -2.2669E-01 | 1.0651E-01 | -1.2956E-02 | -8.8952E-04 | 1.601E-11 |
| 7 | 5.6179 | -3.3087E-02 | 1.0157E-01 | -1.5632E-01 | 1.0332E-01 | -3.511E-02 | 5.8677E-03 | -1.4141E-11 |
| 8 | -88.459 | -1.2196E-01 | 6.1199E-02 | -3.2032E-02 | 2.0845E-02 | -3.8188E-03 | -1.1808E-03 | -3.0852E-10 |
| 9 | 90 | -1.3205E-01 | 6.3427E-02 | -4.0686E-02 | 2.29E-02 | -4.4894E-03 | 1.3575E-04 | -3.6945E-05 |
| 10 | 2.1494 | -2.0598E-02 | 1.9422E-02 | -1.2558E-02 | 2.107E-03 | 1.2014E-04 | -6.4315E-05 | 4.7448E-06 |
| 11 | -9.6844 | -1.5606E-02 | 1.0035E-01 | -6.3732E-02 | 1.8924E-02 | -3.004E-03 | 2.4339E-04 | -7.8738E-06 |
| 12 | 0.25786 | -8.9382E-03 | 3.5669E-02 | -2.2725E-02 | 7.6103E-03 | -1.3438E-03 | 1.1709E-04 | -3.9683E-06 |
| 13 | -8.2314 | -3.1051E-02 | 9.7672E-03 | -2.8101E-03 | 4.5937E-04 | -3.8165E-05 | 1.3882E-06 | -1.3122E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.81 | mm | 0.0192 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.53 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -45.66 | mm | 0.365 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
