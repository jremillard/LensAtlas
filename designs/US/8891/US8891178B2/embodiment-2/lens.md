# Infrared lens, 4 elements, 5.74 mm, f/2.7

- lens: US8891178B2/embodiment-2
- source: US8891178B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 2.7
- half_field_deg: 26
- wavelength_um: 0.8
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.74 mm at f/2.7, with a half field of 26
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
- Half field: 26.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.5008 | 2.369 | 1.524 | element 1, asphere |
| 2 | 2.63081 | 1.041 | air | asphere |
| 3 | infinity | 0.161 | air | stop |
| 4 | -3.6081 | 1.69 | 1.524 | element 2, asphere |
| 5 | -5.1759 | 0.1 | air | asphere |
| 6 | 2.55317 | 2.5 | 1.524 | element 3, asphere |
| 7 | -2.1856 | 0.244 | air | asphere |
| 8 | -1.59324 | 1.062 | 1.616 | element 4, asphere |
| 9 | -3.9953 | 2 | air | asphere |
| 10 | infinity | 0.3 | 1.51 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.55 | 1.51 |  |
| 13 | infinity | 2.451 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.05593 | 8.69184E-03 | -4.42007E-04 | 2.57541E-05 | -2.64866E-06 | 0 | 0 |
| 2 | -6.42055 | 9.32657E-02 | -5.64444E-03 | 6.79312E-03 | -2.951E-04 | 0 | 0 |
| 4 | -0.675502 | 4.97678E-02 | -1.99467E-02 | 1.94802E-02 | -2.05296E-02 | 1.22684E-02 | -2.95526E-03 |
| 5 | -7.85324 | -1.76382E-02 | -3.45383E-03 | 1.9018E-03 | -1.0758E-03 | 2.81804E-04 | -3.06855E-05 |
| 6 | -1.33578 | -1.73398E-02 | 2.71893E-03 | -6.60107E-04 | 3.91233E-05 | 0 | 0 |
| 7 | -2.68525 | -1.82812E-03 | 1.46483E-03 | -5.47915E-04 | 5.14116E-05 | 0 | 0 |
| 8 | -1.97141 | 2.77164E-02 | -3.7385E-03 | 1.1187E-04 | 2.67559E-05 | -1.44567E-06 | 0 |
| 9 | -7.61229 | 2.02439E-02 | 6.02738E-04 | -4.77163E-04 | 1.5265E-05 | 1.9091E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.29 | mm | 0.0743 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -36.14 | mm | 0.289 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.18 | mm | 0.0414 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00003 or the text next to it |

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
