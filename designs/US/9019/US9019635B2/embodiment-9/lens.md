# Miniature camera lens, 6 elements, 4.95 mm, f/2.4

- lens: US9019635B2/embodiment-9
- source: US9019635B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.95
- f_number: 2.4
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical imaging lens assembly
and optical imaging device". It has 6 elements and 12 aspheric surfaces. The focal length is 4.95 mm
at f/2.4, with a half field of 35.8 degrees.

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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.34 | air | stop |
| 2 | 1.721 | 0.794 | 1.535 / 56.3 | element 1, asphere |
| 3 | 40.444 | 0.12 | air | asphere |
| 4 | -19.579 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.699 | 0.438 | air | asphere |
| 6 | 12.458 | 0.441 | 1.614 / 25.6 | element 3, asphere |
| 7 | -3.784 | 0.1 | air | asphere |
| 8 | -1.687 | 0.32 | 1.633 / 23.4 | element 4, asphere |
| 9 | -3.704 | 0.334 | air | asphere |
| 10 | -8.396 | 0.833 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.544 | 0.55 | air | asphere |
| 12 | -1.856 | 0.45 | 1.53 / 55.8 | element 6, asphere |
| 13 | 5.066 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.423 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.17527 | -1.9226E-03 | 5.1729E-04 | 7.196E-03 | -2.047E-02 | 2.0485E-02 | -7.98E-03 |
| 3 | 9.0917 | -2.687E-02 | 3.6279E-02 | -4.7819E-03 | -3.9456E-02 | 3.6368E-02 | -1.4103E-02 |
| 4 | 20 | -4.8821E-02 | 1.2475E-01 | -9.8081E-02 | 1.8316E-02 | 2.3518E-02 | -1.3892E-02 |
| 5 | -3.6959 | -1.8463E-02 | 8.8712E-02 | -5.1957E-02 | 2.1793E-02 | -1.1167E-02 | 1.3876E-02 |
| 6 | -1 | -9.0613E-02 | -5.9185E-02 | 2.8218E-04 | -3.282E-03 | -2.2198E-02 | 2.6078E-02 |
| 7 | -1 | 1.0468E-02 | -7.5926E-02 | 2.0272E-02 | -1.4106E-03 | -4.0661E-03 | 4.4784E-03 |
| 8 | -1.2279 | 2.2721E-01 | -1.7071E-01 | 1.3401E-01 | -7.7733E-02 | 2.4945E-02 | -3.5831E-03 |
| 9 | -10.488 | 9.9385E-02 | -7.0014E-02 | 4.5201E-02 | -2.0248E-02 | 4.7187E-03 | -4.3977E-04 |
| 10 | -1 | -6.0878E-02 | 3.876E-02 | -1.6047E-02 | 3.6133E-03 | -9.0393E-05 | -4.8627E-05 |
| 11 | -2.2903 | -1.4136E-02 | 5.9246E-04 | 1.0158E-02 | -4.319E-03 | 7.5414E-04 | -5.0379E-05 |
| 12 | -5.5607 | -2.1517E-02 | 7.669E-03 | -8.7212E-04 | 1.7404E-05 | 5.3574E-06 | -3.8825E-07 |
| 13 | -4.855 | -2.9606E-02 | 4.887E-03 | -7.5712E-04 | 7.6018E-05 | -5.4688E-06 | 1.8116E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.95 | mm | 0.0198 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.34 | mm | 0.0267 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.91 | mm | 0.0473 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.77 | mm | 0.0382 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
