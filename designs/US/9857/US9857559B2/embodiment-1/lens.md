# Miniature camera lens, 6 elements, 5.96 mm, f/2.6

- lens: US9857559B2/embodiment-1
- source: US9857559B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.96
- f_number: 2.6
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.96 mm at f/2.6, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.52 | air | stop |
| 2 | 1.47 | 0.724 | 1.544 / 55.9 | element 1, asphere |
| 3 | 10.314 | 0.04 | air | asphere |
| 4 | 13.861 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.225 | 0.213 | air | asphere |
| 6 | 2.184 | 0.367 | 1.544 / 55.9 | element 3, asphere |
| 7 | 3.808 | 0.416 | air | asphere |
| 8 | -5.078 | 0.282 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.763 | 0.082 | air | asphere |
| 10 | 2.661 | 0.25 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.218 | 1.469 | air | asphere |
| 12 | -2.55 | 0.564 | 1.544 / 55.9 | element 6, asphere |
| 13 | -5.49 | 0.2 | air | asphere |
| 14 | infinity | 0.248 | 1.517 / 64.2 |  |
| 15 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.1946 | -7.1745E-03 | -1.3657E-02 | 4.2785E-02 | -8.969E-02 | 7.9306E-02 | -2.9319E-02 |
| 3 | 50 | -8.4996E-02 | 1.369E-01 | -4.739E-02 | -1.5905E-01 | 1.9358E-01 | -6.5167E-02 |
| 4 | -16.068 | -1.716E-01 | 3.6558E-01 | -2.9545E-01 | -3.5146E-03 | 1.6061E-01 | -6.4322E-02 |
| 5 | -13.294 | -5.6189E-02 | 2.4124E-01 | -1.9055E-01 | 5.9696E-02 | 3.7867E-02 | 3.3392E-02 |
| 6 | -9.1291 | -8.596E-02 | 6.8717E-03 | -9.9892E-03 | 6.7751E-02 | -3.6768E-02 | 3.3756E-02 |
| 7 | -1.8655 | -6.9795E-02 | -7.805E-02 | 4.9883E-02 | 6.0343E-03 | -2.8121E-02 | 6.8361E-03 |
| 8 | 12.565 | 1.4312E-01 | -4.1327E-01 | 4.0174E-01 | -4.578E-01 | 1.0455E-01 | 4.1473E-02 |
| 9 | 1.3525 | 1.2711E-01 | -2.5818E-01 | 1.0637E-01 | -8.4257E-02 | 2.5202E-02 | 1.9252E-02 |
| 10 | -50 | -2.5156E-01 | 1.1497E-01 | -5.8806E-02 | 1.4106E-02 | 2.0375E-02 | -2.2911E-02 |
| 11 | -8.6049 | -5.9708E-02 | 6.3295E-02 | 2.627E-02 | -3.54E-02 | 1.0639E-03 | 4.0078E-03 |
| 12 | -1 | -8.3429E-02 | 2.6635E-02 | -8.8252E-04 | 6.069E-04 | 1.0922E-04 | -8.3472E-05 |
| 13 | 3.1952 | -1.4058E-01 | 4.6297E-02 | -7.5781E-03 | -1.3933E-04 | 1.0766E-04 | -3.3106E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.96 | mm | 0.0238 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.71 | mm | 0.0697 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.04 | mm | 0.0723 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.39 | mm | 0.0351 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.39 | mm | 0.0751 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
