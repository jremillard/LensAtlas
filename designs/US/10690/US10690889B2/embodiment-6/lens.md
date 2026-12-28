# Miniature camera lens, 5 elements, 3.983 mm, f/2.2

- lens: US10690889B2/embodiment-6
- source: US10690889B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.983
- f_number: 2.2
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.983 mm at
f/2.2, with a half field of 30 degrees.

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
- Half field: 30.0005 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.732182293 | 0.789 | 1.5441 / 56.0637 | element 1, asphere |
| 3 | -4.738320848 | 0.15 | air | asphere |
| 4 | -1.380778654 | 0.356 | 1.66099 / 20.3809 | element 2, asphere |
| 5 | -2.357318126 | 0.166 | air | asphere |
| 6 | -29.85876999 | 0.384 | 1.5441 / 56.0637 | element 3, asphere |
| 7 | -5.304318431 | 0.025 | air | asphere |
| 8 | 2.961246799 | 0.35 | 1.5146 / 56.5244 | element 4, asphere |
| 9 | 1.853263589 | 0.887 | air | asphere |
| 10 | 2.465260613 | 0.406 | 1.5441 / 56.0637 | element 5, asphere |
| 11 | 1.44593775 | 0.237 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.13 |  |
| 13 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -6.464898 | 9.658021E-02 | -1.606079E-02 | -2.882121E-01 | 4.237816E-01 | -2.81157E-01 |
| 3 | 0 | -1.265645E-01 | -1.627994E-02 | -6.311901E-02 | 9.798892E-02 | -5.075765E-02 |
| 4 | 0 | 1.638825E-01 | -2.005493E-02 | -1.621029E-02 | 1.215816E-01 | -4.066664E-02 |
| 5 | 0 | 4.207127E-01 | -5.302771E-01 | 4.436801E-01 | -2.848798E-01 | 1.04385E-01 |
| 6 | 0 | 3.105134E-01 | -5.839879E-01 | 7.773193E-01 | -7.927673E-01 | 3.048218E-01 |
| 7 | 0 | 1.831172E-01 | -4.462185E-01 | 8.2481E-01 | -7.928616E-01 | 2.925153E-01 |
| 8 | 0 | 2.264502E-01 | -7.327635E-01 | 7.35592E-01 | -4.106749E-01 | 8.596226E-02 |
| 9 | 0 | 1.167499E-02 | -1.592351E-01 | 1.019465E-01 | -3.291471E-02 | 4.311295E-03 |
| 10 | -3.31191 | -3.804808E-01 | 3.640379E-01 | -2.246969E-01 | 6.767839E-02 | -7.461613E-03 |
| 11 | -5.400721 | -1.533812E-01 | 7.322779E-02 | -2.603117E-02 | 3.440842E-03 | -2.493294E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9826 | mm | 0.0159 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.42826 | mm | 0.0194 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.85289 | mm | 0.0468 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.7513 | mm | 0.094 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.7505 | mm | 0.086 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.45438 | mm | 0.0596 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- The focus on the axis is not sharp with the printed numbers and F-number. A number may be
  misprinted in the patent.
