# Miniature camera lens, 6 elements, 3.93 mm, f/2.05

- lens: US9958645B2/embodiment-5
- source: US9958645B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.05
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.93 mm at f/2.05, with a half field of 39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.333 | air | stop |
| 2 | 1.408 | 0.565 | 1.544 / 56 | element 1, asphere |
| 3 | 5.764 | 0.063 | air | asphere |
| 4 | 11.786 | 0.237 | 1.639 / 23.3 | element 2, asphere |
| 5 | 3.276 | 0.247 | air | asphere |
| 6 | infinity | 0.007 | air |  |
| 7 | 3.354 | 0.269 | 1.544 / 56 | element 3, asphere |
| 8 | 5.612 | 0.376 | air | asphere |
| 9 | -4.548 | 0.3 | 1.639 / 23.3 | element 4, asphere |
| 10 | -6.077 | 0.158 | air | asphere |
| 11 | 2.535 | 0.34 | 1.544 / 56 | element 5, asphere |
| 12 | 2.335 | 0.263 | air | asphere |
| 13 | 1.92 | 0.639 | 1.535 / 55.8 | element 6, asphere |
| 14 | 1.484 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.44753 | 1.3207E-02 | -2.6361E-02 | 1.9958E-01 | -5.2733E-01 | 5.8979E-01 | -2.8265E-01 | 0 |
| 3 | -90 | -2.5719E-01 | 6.4774E-01 | -1.0807E+00 | 1.3321E+00 | -1.1441E+00 | 3.9983E-01 | 0 |
| 4 | 90 | -4.6049E-01 | 1.4696E+00 | -2.6641E+00 | 3.4353E+00 | -2.7171E+00 | 9.2684E-01 | 0 |
| 5 | -13.625 | -2.0153E-01 | 9.0096E-01 | -1.3523E+00 | 1.2359E+00 | -3.562E-01 | -1.016E-01 | 0 |
| 7 | -88.464 | 5.7959E-02 | -7.0493E-01 | 1.9071E+00 | -3.2513E+00 | 3.1249E+00 | -1.1766E+00 | 0 |
| 8 | -62.533 | -1.0986E-01 | 2.639E-01 | -1.2016E+00 | 2.6793E+00 | -3.3963E+00 | 2.3631E+00 | -6.4904E-01 |
| 9 | 6.1779 | -4.4549E-02 | 1.9293E-01 | -3.6826E-01 | 3.2151E-01 | -1.8628E-01 | 5.2335E-02 | 0 |
| 10 | -6.9501 | -8.7762E-02 | 6.4387E-02 | 4.7749E-02 | -1.5246E-01 | 1.2853E-01 | -4.7054E-02 | 6.3649E-03 |
| 11 | -3.6869 | -3.232E-02 | -6.6263E-02 | 2.9194E-02 | -7.8166E-03 | -3.6349E-03 | 3.0049E-03 | -4.7518E-04 |
| 12 | -23.302 | 6.6027E-02 | -9.1677E-02 | 3.3696E-02 | -5.6907E-03 | -4.7754E-04 | 3.2523E-04 | -3.2129E-05 |
| 13 | -2.3504 | -3.6555E-01 | 2.2728E-01 | -9.1453E-02 | 2.4369E-02 | -3.9839E-03 | 3.5877E-04 | -1.3613E-05 |
| 14 | -1.2382 | -2.8559E-01 | 1.5899E-01 | -6.933E-02 | 1.9664E-02 | -3.3041E-03 | 2.9711E-04 | -1.0951E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.27 | mm | 0.0262 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.18 | mm | 0.0574 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.69 | mm | 0.118 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.64 | mm | 0.245 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -136.7 | mm | 1.09 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -24.97 | mm | 0.2 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
