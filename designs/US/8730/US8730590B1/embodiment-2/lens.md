# Infrared lens, 4 elements, 2.46 mm, f/2.15

- lens: US8730590B1/embodiment-2
- source: US8730590B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 2.15
- half_field_deg: 35.3
- wavelength_um: 0.83
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 2.46 mm at f/2.15, with a half field of 35.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.83 um.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.057 | air | stop |
| 2 | 1.43 | 0.586 | 1.528 | element 1, asphere |
| 3 | 8.445 | 0.405 | air | asphere |
| 4 | 75.274 | 0.255 | 1.616 | element 2, asphere |
| 5 | -17.225 | 0.139 | air | asphere |
| 6 | -1.198 | 0.593 | 1.528 | element 3, asphere |
| 7 | -1.367 | 0.03 | air | asphere |
| 8 | 1.038 | 0.708 | 1.528 | element 4, asphere |
| 9 | 0.844 | 0.522 | air | asphere |
| 10 | infinity | 0.2 | 1.51 |  |
| 11 | infinity | 0.129 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.6106 | 7.557E-02 | -2.7102E-02 | -2.7748E-01 | 7.466E-01 | -1.076E+00 | -3.4791E-01 | 3.0305E-01 |
| 3 | 72.421 | -1.3713E-01 | -2.0497E-01 | 4.0615E-02 | -1.2178E-01 | -4.5766E-01 | 1.9063E-01 | 1.6364E-01 |
| 4 | 30 | -2.4858E-01 | -7.3171E-01 | -9.4164E-01 | 4.8044E+00 | -4.642E+00 | -3.1559E-01 | 2.2136E+00 |
| 5 | -30 | 6.2278E-01 | -1.9437E+00 | 1.5206E+00 | 2.5976E-01 | -4.8427E-01 | 1.1586E-02 | 4.3158E-02 |
| 6 | -15.891 | 6.651E-01 | -7.9669E-01 | -1.0213E+00 | 2.429E+00 | -1.3697E+00 | -1.2558E-02 | 1.8568E-01 |
| 7 | -0.29351 | -7.6557E-03 | -1.2431E-01 | 2.5887E-01 | -1.8572E-01 | 1.7789E-02 | 5.7667E-03 | 3.165E-02 |
| 8 | -6.8987 | -6.6669E-02 | -5.3007E-01 | 7.6922E-01 | -5.3925E-01 | 2.3275E-01 | -5.7972E-02 | 6.2233E-03 |
| 9 | -2.42 | -1.7675E-01 | 2.6299E-02 | 6.53E-02 | -6.2332E-02 | 2.6272E-02 | -5.7117E-03 | 5.2166E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 22.79 | mm | 0.182 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 88.51 | mm | 0.708 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 32.96 | mm | 0.264 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers, wavelength.
- The table prints no Abbe numbers; its last column is the focal length of each lens element.
- **Doubtful value** `f_element3` (calculated 86.3702): the printed element focal length 88.51 is
  not met (86.37 calculated); the element is weak, so the three-digit index and rounded radii shift
  it.
