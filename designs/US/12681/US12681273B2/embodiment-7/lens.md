# Wide-angle lens, 7 elements, 2.66 mm, f/2.25

- lens: US12681273B2/embodiment-7
- source: US12681273B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2.25
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 12 aspheric surfaces. The focal length
is 2.66 mm at f/2.25, with a half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.1126 | 0.784 | 1.767 / 49.2 | element 1 |
| 2 | 2.0509 | 1.406 | air |  |
| 3 | -100.1296 | 0.691 | 1.671 / 19.5 | element 2, asphere |
| 4 | 9.5954 | 0.365 | air | asphere |
| 5 | infinity | -0.075 | air |  |
| 6 | 68.3878 | 1.497 | 1.642 / 22.5 | element 3, asphere |
| 7 | -12.6786 | 0.326 | air | asphere |
| 8 | infinity | 0.1 | air | stop |
| 9 | -32.8637 | 1.354 | 1.693 / 53 | element 4, asphere |
| 10 | -3.7189 | 0.865 | air | asphere |
| 11 | infinity | 0 | air |  |
| 12 | 4.0342 | 2.014 | 1.545 / 56 | element 5, asphere |
| 13 | -3.7694 | 0.25 | air | asphere |
| 14 | -3.3714 | 0.5 | 1.671 / 19.5 | element 6, asphere |
| 15 | 7.3845 | 0.169 | air | asphere |
| 16 | 3.5738 | 2.104 | 1.545 / 56 | element 7, asphere |
| 17 | 10.9188 | 0.4 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 1.195 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 90 | 1.570416E-02 | 3.062983E-03 | -4.923495E-03 | 2.734608E-03 | -9.003492E-04 | 1.541518E-04 | -1.082437E-05 |
| 4 | 37.1461 | 4.001321E-02 | 1.729824E-02 | -1.763711E-02 | 1.32547E-02 | -3.651437E-03 | 3.567838E-06 | 1.328074E-05 |
| 6 | 90 | 3.166678E-02 | 9.011717E-03 | -4.580473E-03 | 4.625754E-03 | -1.207252E-03 | -8.783624E-05 | 2.407269E-05 |
| 7 | 0.227855 | 2.884054E-02 | -5.382115E-03 | 6.41571E-03 | -3.683275E-03 | 4.75823E-04 | 8.167232E-04 | -2.931513E-04 |
| 9 | -61.2064 | 1.487481E-02 | -5.656471E-03 | 6.896587E-04 | -1.016213E-04 | -5.781752E-18 | 0 | 0 |
| 10 | 0.457886 | -2.557562E-03 | -1.826472E-03 | 4.924758E-05 | 2.433517E-05 | -1.56126E-05 | 0 | 0 |
| 12 | -2.61697 | 3.901606E-03 | -1.723678E-03 | 2.842909E-04 | 2.005834E-04 | -1.750423E-04 | 5.016943E-05 | -5.277057E-06 |
| 13 | -0.814951 | -1.136565E-02 | 2.051217E-03 | 5.941852E-04 | -2.373174E-04 | -4.245718E-05 | 2.740313E-05 | -3.359081E-06 |
| 14 | -0.814951 | -1.136565E-02 | 2.051217E-03 | 5.941852E-04 | -2.373174E-04 | -4.245718E-05 | 2.740313E-05 | -3.359081E-06 |
| 15 | 6.17636 | -1.180368E-04 | 1.491665E-03 | -1.239532E-03 | 5.583734E-04 | -1.358752E-04 | 1.63301E-05 | -7.83015E-07 |
| 16 | -6.57503 | 2.24703E-03 | -1.206609E-03 | 1.8164E-04 | 2.135871E-05 | -7.376708E-06 | 6.635631E-07 | -2.085795E-08 |
| 17 | 6.8053 | -8.628672E-03 | -3.576929E-05 | 1.526231E-04 | -4.301937E-05 | 6.181997E-06 | -3.937451E-07 | 8.562046E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.03 | mm | 0.0322 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.01 | mm | 0.104 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.79 | mm | 0.134 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.94 | mm | 0.0475 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.93 | mm | 0.0314 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.39 | mm | 0.0271 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.86 | mm | 0.0709 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
