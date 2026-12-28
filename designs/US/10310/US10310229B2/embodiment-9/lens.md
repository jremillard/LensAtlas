# Infrared lens, 6 elements, 4.02 mm, f/2.13

- lens: US10310229B2/embodiment-9
- source: US10310229B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.02
- f_number: 2.13
- half_field_deg: 35.7
- wavelength_um: 0.865
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.02 mm at f/2.13, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.865 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.832 | 0.239 | 1.534 / 55.9 | element 1, asphere |
| 2 | 1.808 | 0.098 | air | asphere |
| 3 | 1.621 | 0.53 | 1.544 / 55.9 | element 2, asphere |
| 4 | -15.309 | -0.04 | air | asphere |
| 5 | infinity | 0.092 | air | stop |
| 6 | 7.96 | 0.375 | 1.661 / 20.3 | element 3, asphere |
| 7 | 2.329 | 0.436 | air | asphere |
| 8 | 34.518 | 0.324 | 1.642 / 22.5 | element 4, asphere |
| 9 | 36.318 | 0.373 | air | asphere |
| 10 | -20.403 | 0.246 | 1.66 / 20.3 | element 5, asphere |
| 11 | -366.382 | 0.245 | air | asphere |
| 12 | 1.753 | 0.783 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.52 | 0.32 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.543 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1929 | -4.9173E-02 | -6.269E-04 | -4.4731E-02 | 4.5575E-02 | -1.5043E-02 | 1.1884E-03 | 0 |
| 2 | -4.0744 | -7.4492E-02 | -4.4999E-02 | 6.0848E-02 | 1.2947E-02 | -2.9339E-02 | 8.5054E-03 | 0 |
| 3 | -1.6236 | -4.2457E-02 | -1.6475E-02 | 4.3495E-02 | 4.679E-03 | -1.9276E-02 | 9.2983E-04 | 0 |
| 4 | -90 | -7.8175E-02 | 1.5251E-01 | -2.2876E-01 | 1.842E-01 | -7.3932E-02 | 7.9187E-03 | 0 |
| 6 | 0.83966 | -7.8257E-02 | 2.4331E-01 | -3.0753E-01 | 2.6807E-01 | -1.3855E-01 | 3.7143E-02 | 0 |
| 7 | -10.806 | 8.3906E-02 | 3.3473E-02 | 8.0628E-03 | -2.7895E-02 | 1.4662E-02 | 2.2539E-02 | 0 |
| 8 | -77.796 | -9.4184E-02 | -1.2722E-01 | 4.8865E-01 | -9.345E-01 | 9.7287E-01 | -4.9482E-01 | 8.5564E-02 |
| 9 | 20 | -5.6943E-02 | -1.8585E-01 | 3.7387E-01 | -4.2302E-01 | 2.575E-01 | -6.1456E-02 | 0 |
| 10 | -6.6081 | 8.2623E-02 | -2.7127E-01 | 5.1875E-01 | -9.3058E-01 | 9.227E-01 | -4.792E-01 | 9.8871E-02 |
| 11 | -1 | -1.6761E-01 | 3.6797E-01 | -5.4746E-01 | 4.3047E-01 | -1.9846E-01 | 4.842E-02 | -4.6354E-03 |
| 12 | -14.372 | -1.5638E-01 | 5.5642E-02 | -2.6745E-03 | -3.4016E-03 | 1.0114E-03 | -1.1746E-04 | 5.0633E-06 |
| 13 | -5.0526 | -9.454E-02 | 3.7738E-02 | -1.1707E-02 | 2.2384E-03 | -2.3661E-04 | 1.0349E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.02 | mm | 0.0161 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 105.7 | mm | 0.846 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.12 | mm | 0.041 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1013.89 | mm | 8.11 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.73 | mm | 0.262 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 127.95 | mm | 1.02 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
- **Doubtful value** `f_element1` (calculated 104.779): very weak element; its printed focal length
  is very sensitive to the rounding of radii, thickness and index (calculated 104.8, printed
  105.70).
- **Doubtful value** `f_element6` (calculated 126.102): very weak element; its printed focal length
  is very sensitive to the rounding of radii, thickness and index (calculated 126.1, printed
  127.95).
