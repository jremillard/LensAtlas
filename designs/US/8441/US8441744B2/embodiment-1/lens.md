# Miniature camera lens, 4 elements, 4.27 mm, f/2.8

- lens: US8441744B2/embodiment-1
- source: US8441744B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.8
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image system". It has
4 elements and 8 aspheric surfaces. The focal length is 4.27 mm at f/2.8, with a half field of 33.1
degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.131 | air | stop |
| 2 | 1.54615 | 0.547 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.8501 | 0.07 | air | asphere |
| 4 | -23.6407 | 0.262 | 1.544 / 55.9 | element 2, asphere |
| 5 | -5.1548 | 0.388 | air | asphere |
| 6 | -1.26944 | 0.676 | 1.65 / 21.4 | element 3, asphere |
| 7 | -2.56757 | 0.556 | air | asphere |
| 8 | 1.91166 | 0.85 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.88903 | 0.8 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.631 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.696727 | 2.75108E-03 | -6.47529E-02 | 1.57815E-01 | -4.96029E-01 | 2.37628E-01 | 1.38137E-01 | -3.34711E-01 |
| 3 | 54.4708 | -2.83902E-01 | -1.71499E-01 | 4.82137E-01 | -2.56953E-01 | -2.17433E-01 | -9.49383E-02 | 1.98731E-01 |
| 4 | -1 | -3.54246E-01 | 2.32364E-01 | 5.27183E-01 | -1.50755E-01 | -2.94214E-01 | -4.87397E-01 | 6.09278E-01 |
| 5 | -1 | -1.85908E-01 | 2.60392E-01 | 5.53542E-01 | -8.82112E-01 | 3.39222E-01 | 1.40352E-02 | -2.11255E-01 |
| 6 | -5.85916 | -5.3984E-01 | 7.05538E-01 | -4.45739E-01 | 1.15831E-01 | -1.46536E-01 | 1.7818E-01 | -3.3754E-01 |
| 7 | 0.943564 | -1.73752E-01 | 2.61171E-01 | -1.22877E-01 | 7.55238E-02 | -1.55065E-02 | -2.92932E-02 | 1.67067E-02 |
| 8 | -7.98849 | -1.63037E-01 | 6.0469E-02 | -9.26158E-03 | 1.85516E-04 | -1.97813E-04 | -1.30795E-04 | 5.79195E-05 |
| 9 | -5.66069 | -9.6092E-02 | 2.92936E-02 | -6.18718E-03 | 6.3293E-04 | -1.75723E-05 | -4.54229E-06 | 1.19401E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.05 | mm | 0.0964 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 23.97 | mm | 0.192 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
