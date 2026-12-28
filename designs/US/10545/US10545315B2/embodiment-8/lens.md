# Miniature camera lens, 5 elements, 9.89 mm, f/2.8

- lens: US10545315B2/embodiment-8
- source: US10545315B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.89
- f_number: 2.8
- half_field_deg: 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 9.89 mm at f/2.8, with a half field of 14.9 degrees.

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
- Half field: 14.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.751 | air | stop |
| 2 | 2.442 | 1.283 | 1.545 / 56.1 | element 1, asphere |
| 3 | -90.909 | 0.1 | air | asphere |
| 4 | 47.619 | 0.35 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.733 | 0.583 | air | asphere |
| 6 | 3.202 | 1.147 | 1.671 / 19.3 | element 3, asphere |
| 7 | -30.802 | 0.219 | air | asphere |
| 8 | -3.798 | 0.35 | 1.66 / 20.4 | element 4, asphere |
| 9 | -123.457 | 0.761 | air | asphere |
| 10 | -2.881 | 1.259 | 1.544 / 56 | element 5, asphere |
| 11 | -4.498 | 1.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.10451 | -1.3419E-03 | -1.6155E-04 | 2.7971E-04 | -2.0738E-04 | 6.4984E-05 | -6.8927E-06 | 0 |
| 3 | -90 | 2.3581E-02 | -1.4959E-02 | 5.6791E-03 | -9.4292E-04 | -6.0987E-05 | 2.8801E-05 | 0 |
| 4 | 40.12 | 3.7673E-02 | -2.8161E-02 | 9.4943E-03 | -3.1066E-04 | -7.7497E-04 | 1.537E-04 | 0 |
| 5 | -2.8343 | 4.9739E-02 | -1.8754E-02 | 7.065E-03 | 2.4433E-03 | -1.969E-03 | 3.7353E-04 | 0 |
| 6 | -1.2561 | -1.658E-03 | -1.6343E-05 | -4.3484E-03 | 4.7253E-03 | -1.5493E-03 | 1.7894E-04 | 0 |
| 7 | -98.538 | -4.5069E-02 | -7.7786E-03 | 2.3271E-02 | -1.2662E-02 | 2.8955E-03 | -2.2973E-04 | 0 |
| 8 | -29.489 | 4.9568E-02 | 6.7221E-03 | -5.4686E-02 | 6.2766E-02 | -3.7478E-02 | 1.0866E-02 | -1.2105E-03 |
| 9 | 98.576 | 1.7142E-01 | -8.5227E-05 | -7.9438E-02 | 9.3026E-02 | -5.828E-02 | 1.8851E-02 | -2.4621E-03 |
| 10 | 0.39427 | 2.6882E-02 | -4.0059E-02 | 9.9393E-02 | -1.2532E-01 | 8.3916E-02 | -2.7852E-02 | 3.6804E-03 |
| 11 | 2.6901 | 3.3059E-03 | -3.1898E-03 | 3.966E-03 | -3.0742E-03 | 1.177E-03 | -2.1949E-04 | 1.5669E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.89 | mm | 0.0396 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.41 | mm | 0.0353 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.38 | mm | 0.035 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.94 | mm | 0.0475 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.3 | mm | 0.162 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
