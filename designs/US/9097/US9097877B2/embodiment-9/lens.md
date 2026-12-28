# Miniature camera lens, 5 elements, 2.86 mm, f/2.6

- lens: US9097877B2/embodiment-9
- source: US9097877B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.6
- half_field_deg: 40.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 5 elements and 10 aspheric surfaces. The focal length is 2.86 mm at f/2.6,
with a half field of 40.5 degrees.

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
- Half field: 40.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.797 | 0.279 | 1.634 / 23.8 | element 1, asphere |
| 2 | 8.828 | 0.064 | air | asphere |
| 3 | infinity | 0.001 | air | stop |
| 4 | 2.236 | 0.469 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.043 | 0.256 | air | asphere |
| 6 | -1.974 | 0.412 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.247 | 0.121 | air | asphere |
| 8 | -1.254 | 0.456 | 1.65 / 21.4 | element 4, asphere |
| 9 | 75.951 | 0.367 | air | asphere |
| 10 | 0.818 | 0.8 | 1.583 / 30.2 | element 5, asphere |
| 11 | 1.065 | 0.7 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.346 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -42.484 | -3.6993E-02 | 1.1049E-01 | 2.9489E-01 | -8.2487E-01 | 6.2074E-01 | 1.5195E+00 | -1.7965E+00 |
| 2 | 1 | -2.9204E-01 | 1.0947E+00 | -8.1292E-01 | -1.6758E+00 | 6.7151E+00 | -1.461E+00 | 6.5913E-01 |
| 4 | -3.1268 | -4.9799E-01 | 2.9408E+00 | -2.689E+01 | 1.6618E+02 | -5.9514E+02 | 1.1133E+03 | -8.4755E+02 |
| 5 | 28.455 | -3.9926E-01 | -4.0346E-01 | 2.2541E+00 | -1.3359E+01 | 3.9591E+01 | -5.6452E+01 | 3.0476E+01 |
| 6 | 1.9094 | -2.2117E-01 | -2.0378E+00 | 1.1818E+01 | -4.4754E+01 | 9.249E+01 | -9.0263E+01 | 3.4039E+01 |
| 7 | -0.0094868 | -2.5635E-01 | -3.241E+00 | 1.7227E+01 | -4.2012E+01 | 5.7468E+01 | -4.1872E+01 | 1.2954E+01 |
| 8 | -16.874 | -1.9546E+00 | 2.5408E+00 | -1.5949E+00 | 5.0564E+00 | -1.0368E+01 | 8.1175E+00 | -2.104E+00 |
| 9 | -50 | -1.387E+00 | 3.0348E+00 | -5.1662E+00 | 6.0577E+00 | -4.0493E+00 | 1.3923E+00 | -1.9241E-01 |
| 10 | -3.7871 | -2.4867E-01 | 8.1946E-02 | 1.3728E-02 | -4.3614E-02 | 3.2424E-02 | -1.0774E-02 | 1.3167E-03 |
| 11 | -2.1991 | -2.0688E-01 | 1.1315E-01 | -4.2246E-02 | 8.4177E-03 | -4.3197E-04 | -1.0659E-04 | 1.2414E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 95.35 | mm | 0.763 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.19 | mm | 0.0415 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
