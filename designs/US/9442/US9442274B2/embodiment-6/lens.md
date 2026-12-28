# Miniature camera lens, 6 elements, 4.06 mm, f/2.4

- lens: US9442274B2/embodiment-6
- source: US9442274B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.4
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.06 mm at f/2.4, with a half field of 36.8 degrees.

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
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.904 | 0.424 | 1.544 / 55.9 | element 1, asphere |
| 3 | -14.715 | 0.15 | air | asphere |
| 4 | 3.32 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.56 | 0.49 | air | asphere |
| 6 | -14.858 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -4.051 | 0.413 | air | asphere |
| 8 | -1.257 | 0.408 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.428 | 0.15 | air | asphere |
| 10 | -7.003 | 0.28 | 1.634 / 23.8 | element 5, asphere |
| 11 | -37.57 | 0.05 | air | asphere |
| 12 | 1.283 | 0.8 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.343 | 0.6 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.766 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.8638 | -2.2933E-02 | -1.3139E-03 | -7.6714E-02 | 7.9011E-02 | -3.8137E-02 | -4.9329E-02 | 0 |
| 3 | -1 | -3.9836E-03 | -1.193E-02 | 1.7094E-02 | -1.2705E-01 | 1.1507E-01 | -7.1093E-02 | 0 |
| 4 | -1 | -1.3209E-01 | 1.4218E-01 | 1.2565E-02 | -2.4296E-01 | 2.1154E-01 | -4.7547E-02 | 0 |
| 5 | -4.3213 | -2.7017E-02 | 8.6301E-02 | 5.9641E-02 | -2.1701E-01 | 1.7928E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -4.3767E-02 | -1.3668E-01 | 3.2481E-01 | -5.9825E-01 | 5.0766E-01 | -1.2345E-01 | -6.7115E-03 |
| 7 | 1 | 4.7553E-02 | -1.4276E-01 | 2.2573E-01 | -3.0854E-01 | 2.1923E-01 | -6.0235E-02 | 6.0175E-03 |
| 8 | -6.8589 | -9.091E-02 | 1.1968E-01 | -3.6144E-02 | 5.4138E-03 | -1.2034E-03 | 1.3788E-04 | 0 |
| 9 | -1.3152 | -5.4251E-02 | 1.3023E-01 | -1.5047E-01 | 1.3158E-01 | -5.7895E-02 | 1.1883E-02 | -9.2321E-04 |
| 10 | -20 | 4.9547E-02 | -3.002E-02 | 7.8411E-03 | -1.2838E-03 | 5.0352E-05 | 9.2507E-06 | 0 |
| 11 | 1.8346 | 1.031E-02 | -1.6957E-02 | 8.4144E-03 | -2.6774E-03 | 5.952E-04 | -8.5356E-05 | 5.3007E-06 |
| 12 | -5.3342 | -5.065E-02 | -1.5981E-02 | 1.188E-02 | -2.5261E-03 | 2.4133E-04 | -9.0649E-06 | 2.6671E-08 |
| 13 | -3.7961 | -5.672E-02 | 8.6463E-03 | -6.8994E-04 | -9.5812E-05 | 2.9114E-05 | -3.0641E-06 | 1.4623E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.13 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.88 | mm | 0.039 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.32 | mm | 0.0826 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -119.08 | mm | 0.953 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.62 | mm | 0.109 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.27 | mm | 0.0742 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- **Doubtful value** `f_element4` (calculated -121.093): very weak element (printed -119.08, calc
  -121.09); rounded table values.
