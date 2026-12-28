# Wide-angle lens, 5 elements, 1 mm, f/1.96

- lens: US11966011B2/embodiment-7
- source: US11966011B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.96
- half_field_deg: 102.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 6 aspheric surfaces. The focal length is 1 mm at f/1.96, with a
half field of 102.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 80 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 102.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 1 | 1.84 / 42.9 | element 1 |
| 2 | 3.778 | 2.041 | air |  |
| 3 | 6.031 | 0.8 | 1.56 / 36.7 | element 2, asphere |
| 4 | 0.748 | 0.901 | air | asphere |
| 5 | 1.586 | 1.465 | 1.58 / 30.8 | element 3, asphere |
| 6 | 4.634 | 0.113 | air | asphere |
| 7 | infinity | 0.15 | air | stop in the patent, stop |
| 8 | 5.404 | 1.34 | 1.49 / 70.4 | 7 in the patent, element 4 |
| 9 | -1.692 | 0.512 | air | 8 in the patent |
| 10 | 3.138 | 1.785 | 1.53 / 56.7 | 9 in the patent, element 5, asphere |
| 11 | -6.255 | 0.56 | air | 10 in the patent, asphere |
| 12 | infinity | 0.7 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.2382 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0.8453 | -3.171E-02 | 4.325E-03 | -2.1E-04 |
| 4 | -0.7017 | -1.5387E-01 | -5.534E-02 | 4.503E-03 |
| 5 | 0.4869 | -2.916E-02 | -4.75E-02 | 1.0628E-02 |
| 6 | -18.6436 | 1.1292E-01 | -1.1832E-01 | 1.9508E-01 |
| 10 | -0.5165 | -3.46E-03 | -4.83E-03 | -7.3E-04 |
| 11 | 6.3114 | 8.6128E-02 | -3.431E-02 | 3.598E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.8 | mm | 0.0624 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.61 | mm | 0.0129 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.48 | mm | 0.0278 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  object distance.
- **Doubtful value** `f_element3` (calculated 3.53384): 3.48 vs 3.534 from the table; rounded index.
- **Doubtful value** `f_element5` (calculated 4.2206): printed f5 3.74 but the printed radii,
  thickness and index 1.53 give 4.22; rows match the table.
