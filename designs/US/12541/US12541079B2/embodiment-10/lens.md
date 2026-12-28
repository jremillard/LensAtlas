# Infrared lens, 3 elements, 1.14 mm, f/1.37

- lens: US12541079B2/embodiment-10
- source: US12541079B2
- example: Embodiment 10, TABLE-US-00028 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.14
- f_number: 1.37
- half_field_deg: 28.9
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.14 mm at f/1.37, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 0.9194 | 0.341 | 1.73 / 35 | element 1, asphere |
| 3 | -7.4337 | 0.02 | air | asphere |
| 4 | infinity | 0.3 | air |  |
| 5 | -0.2815 | 0.16 | 1.717 / 27.8 | element 2, asphere |
| 6 | -0.2849 | 0.03 | air | asphere |
| 7 | -67.5976 | 0.509 | 1.717 / 27.8 | element 3, asphere |
| 8 | 1.9826 | 0.09 | air | asphere |
| 9 | infinity | 0.15 | 1.508 / 64.2 |  |
| 10 | infinity | 0.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.10611 | 1.5813184E-02 | -2.7870971E+00 | -1.1550682E+01 | 3.6784495E+02 | -4.8368131E+03 | 2.534324E+04 | -5.1426553E+04 |
| 3 | -90 | -9.7069846E-01 | -5.1956669E+00 | 3.3399611E+01 | -2.1026108E+02 | 7.0294379E+02 | -5.7756859E+02 | -1.8773211E+03 |
| 5 | -1.05465 | 4.9884942E+00 | -6.9660586E+01 | 2.306518E+03 | -4.0231951E+04 | 4.6909585E+05 | -3.8954632E+06 | 2.2517327E+07 |
| 6 | -8.37106 | -1.2183665E+01 | 3.1991442E+02 | -6.705216E+03 | 1.11792E+05 | -1.267406E+06 | 9.4522773E+06 | -4.5170141E+07 |
| 7 | 90 | 2.0062981E+01 | -7.3691093E+02 | 1.9213516E+04 | -3.6349728E+05 | 5.0179568E+06 | -5.0823405E+07 | 3.7915481E+08 |
| 8 | 0.592175 | -1.2437819E-01 | -6.7446842E+01 | 2.1374943E+03 | -3.8465254E+04 | 4.5135691E+05 | -3.6511474E+06 | 2.096302E+07 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | -8.4872262E+07 | 1.8551136E+08 | -1.7721625E+08 | 0 | 0 | 0 | 0 |
| 6 | 1.3082229E+08 | -2.0272779E+08 | 1.206575E+08 | 0 | 0 | 0 | 0 |
| 7 | -2.0839209E+09 | 8.3895898E+09 | -2.4376157E+10 | 4.9657236E+10 | -6.7191731E+10 | 5.4178261E+10 | -1.9683987E+10 |
| 8 | -8.6635314E+07 | 2.582495E+08 | -5.4959212E+08 | 8.1342905E+08 | -7.9460327E+08 | 4.6013928E+08 | -1.1953329E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.006 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
