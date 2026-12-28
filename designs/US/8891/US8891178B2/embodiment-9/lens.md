# Infrared lens, 4 elements, 4.83 mm, f/2.6

- lens: US8891178B2/embodiment-9
- source: US8891178B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.83
- f_number: 2.6
- half_field_deg: 30.4
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 4.83 mm at f/2.6, with a half field of 30.4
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
- Half field: 30.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.2948 | 0.498 | 1.507 | element 1, asphere |
| 2 | -9.0071 | 0.15 | air | asphere |
| 3 | infinity | 0.266 | air | stop |
| 4 | -1.57646 | 1.168 | 1.537 | element 2, asphere |
| 5 | -7.5097 | 0.15 | air | asphere |
| 6 | 1.75136 | 2.388 | 1.537 | element 3, asphere |
| 7 | -1.98104 | 0.351 | air | asphere |
| 8 | -1.01121 | 1.03 | 1.622 | element 4, asphere |
| 9 | -2.01376 | 2 | air | asphere |
| 10 | infinity | 0.55 | 1.51 |  |
| 11 | infinity | 1.424 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -10 | 6.19246E-02 | 1.08579E-02 | -1.18517E-02 | 6.65404E-03 | 0 | 0 |
| 2 | -10 | 1.2911E-01 | -1.69671E-02 | 1.34437E-02 | -2.35857E-03 | 0 | 0 |
| 4 | -3.24237 | 7.12407E-02 | -1.15906E-01 | 8.80044E-02 | -5.36583E-02 | 1.22686E-02 | -2.95524E-03 |
| 5 | -1.05262 | -1.47859E-02 | -2.52212E-02 | 9.54154E-03 | -2.23788E-03 | 8.09643E-05 | -2.0931E-05 |
| 6 | -2.66297 | -7.33198E-03 | 5.43922E-03 | -1.46754E-03 | 7.24853E-05 | 0 | 0 |
| 7 | -3.91057 | 8.36212E-03 | 2.31378E-03 | -8.58323E-04 | 7.08339E-05 | 0 | 0 |
| 8 | -1.85849 | 3.44626E-02 | -1.92032E-03 | 3.34966E-04 | -1.99488E-05 | 0 | 0 |
| 9 | -2.23851 | 2.86259E-02 | 1.61385E-03 | 2.92661E-05 | -2.10776E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.83 | mm | 0.0193 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.99 | mm | 0.0319 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.23 | mm | 0.0178 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 15.69 | mm | 0.126 | printed | TABLE-US-00024 or the text next to it |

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
