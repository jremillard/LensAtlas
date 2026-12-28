# Infrared lens, 4 elements, 6.93 mm, f/2.8

- lens: US8891178B2/embodiment-10
- source: US8891178B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6.93
- f_number: 2.8
- half_field_deg: 22.1
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 6.93 mm at f/2.8, with a half field of 22.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.8 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.4843 | 1.144 | 1.571 | element 1, asphere |
| 2 | -13.7299 | 0.85 | air | asphere |
| 3 | infinity | 0.815 | air | stop |
| 4 | -0.92077 | 0.35 | 1.571 | element 2, asphere |
| 5 | -4.3543 | 0.082 | air | asphere |
| 6 | 1.29609 | 2.5 | 1.528 | element 3, asphere |
| 7 | -1.72597 | 0.278 | air | asphere |
| 8 | -1.19023 | 1.751 | 1.571 | element 4, asphere |
| 9 | -2.62792 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.4 | 1.51 |  |
| 13 | infinity | 2.002 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -18.4116 | 1.94583E-03 | -4.94882E-04 | -6.53026E-05 | -9.52046E-06 | 0 | 0 |
| 2 | -11.5358 | 2.82324E-03 | -1.6385E-03 | -1.75717E-04 | 3.40279E-05 | 0 | 0 |
| 4 | -5.49134 | 1.52469E-02 | -3.01915E-02 | 2.17558E-02 | -1.75123E-02 | 8.80614E-03 | -1.92436E-03 |
| 5 | -99 | 2.50102E-02 | -2.52152E-02 | 3.42044E-03 | 1.65285E-03 | -9.21466E-04 | 1.26741E-04 |
| 6 | -7.76685 | 1.39212E-02 | -7.82303E-03 | 1.61177E-03 | -2.93393E-04 | 0 | 0 |
| 7 | -2.10839 | 2.01672E-03 | 2.74231E-03 | -9.33685E-04 | 6.84716E-05 | 0 | 0 |
| 8 | -1.18759 | 4.29527E-02 | -7.22709E-03 | 9.84953E-04 | -4.58319E-05 | 0 | 0 |
| 9 | -1.1275 | 1.01411E-02 | -2.03315E-04 | 1.0476E-05 | -2.68873E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.93 | mm | 0.0277 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.13 | mm | 0.017 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.96 | mm | 0.0157 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.14 | mm | 0.0891 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- Indices and focal lengths are for 800 nm; no Abbe numbers are printed.
