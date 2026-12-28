# Miniature camera lens, 3 elements, 2.03 mm, f/2.6

- lens: US8724235B2/embodiment-9
- source: US8724235B2
- example: Embodiment 9, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.6
- half_field_deg: 34.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.03 mm at f/2.6, with a half field of
34.2 degrees.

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
- Half field: 34.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.09671 | 0.519 | 1.592 / 68.4 | element 1, asphere |
| 2 | -1.22028 | -0.061 | air | asphere |
| 3 | infinity | 0.392 | air | stop |
| 4 | -0.53871 | 0.312 | 1.65 / 21.4 | element 2, asphere |
| 5 | -0.81888 | 0.177 | air | asphere |
| 6 | 1.66944 | 0.554 | 1.535 / 56.3 | element 3, asphere |
| 7 | 1.23015 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | -8.39365E-02 | -2.53474E+00 | 5.38057E+00 | -1.4544E+01 | 2.02833E+01 | -1.3319E+02 | 3.62824E+01 |
| 2 | -3.42622 | -7.99623E-01 | 4.04376E-01 | -4.62683E-01 | -7.22216E-01 | -4.31792E-03 | -1.46219E-02 | -1.29655E-02 |
| 4 | -3.73846 | -1.48121E+00 | 6.74584E+00 | 3.17132E+01 | -1.94391E+02 | 2.33924E+02 | -4.52054E-03 | -7.38469E-02 |
| 5 | -1.93657 | -4.27612E-02 | 2.51028E-01 | 1.07546E+01 | 2.03525E+01 | -1.74577E+02 | 2.4234E+02 | -7.57803E+01 |
| 6 | -11.2363 | -9.12753E-01 | 1.17067E+00 | -7.68269E-01 | 4.86232E-01 | -1.25649E-01 | -3.94104E-01 | -5.23459E-01 |
| 7 | -5.45217 | -4.68042E-01 | 4.2423E-01 | -2.87332E-01 | 6.03333E-02 | 2.40498E-02 | 6.30954E-03 | -1.79405E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.32 | mm | 0.0346 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.6 | mm | 0.125 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
