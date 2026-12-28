# Infrared lens, 5 elements, 5.98 mm, f/1.45

- lens: US9488807B2/embodiment-1
- source: US9488807B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.98
- f_number: 1.45
- half_field_deg: 27.4
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.98 mm at f/1.45, with a half field of 27.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.07 | air | stop |
| 2 | 2.44 | 1.513 | 1.527 / 55.7 | element 1, asphere |
| 3 | 4.436 | 0.301 | air | asphere |
| 4 | 2.046 | 0.33 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.5 | 0.875 | air | asphere |
| 6 | -6.735 | 1.117 | 1.62 / 23.5 | element 3, asphere |
| 7 | 17.073 | 0.137 | air | asphere |
| 8 | 3.343 | 0.886 | 1.527 / 55.7 | element 4, asphere |
| 9 | -2.555 | 0.302 | air | asphere |
| 10 | -1.857 | 0.5 | 1.527 / 55.7 | element 5, asphere |
| 11 | 6.75 | 0.2 | air | asphere |
| 12 | infinity | 0.26 | 1.51 / 64.2 |  |
| 13 | infinity | 0.564 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.521 | 2.2909E-02 | -4.457E-03 | 2.2754E-03 | -3.7784E-04 | -8.1699E-05 | 4.0132E-05 | -4.1896E-06 |
| 3 | 3.7605 | -3.9338E-02 | 1.8513E-02 | -1.5644E-02 | 9.4147E-03 | -3.4797E-03 | 6.8044E-04 | -5.5551E-05 |
| 4 | -2.5517 | 4.0345E-03 | -1.9969E-02 | 1.7085E-02 | -1.3695E-02 | 6.3616E-03 | -1.4997E-03 | 1.4482E-04 |
| 5 | -25.148 | 1.6936E-01 | -2.1628E-01 | 1.9649E-01 | -1.2644E-01 | 5.1697E-02 | -1.1844E-02 | 1.1663E-03 |
| 6 | 12.647 | -1.8053E-02 | 6.7674E-03 | -9.467E-03 | 1.055E-02 | -6.6365E-03 | 2.1996E-03 | -3.0328E-04 |
| 7 | 81.166 | -9.297E-02 | 1.5266E-02 | -1.206E-03 | 9.1945E-04 | -3.2015E-04 | 6.6599E-06 | 4.2351E-06 |
| 8 | -1.1164 | -6.5159E-02 | -5.7916E-03 | 2.6073E-03 | -7.5684E-03 | 5.6594E-03 | -1.6583E-03 | 1.7273E-04 |
| 9 | -1.2137 | 1.1078E-01 | -4.7553E-02 | -8.8012E-04 | 6.1641E-03 | -1.9054E-03 | 2.504E-04 | -1.2591E-05 |
| 10 | -7.6767 | -3.6619E-03 | -9.7065E-03 | 5.9893E-03 | -1.1743E-03 | 8.6082E-05 | 2.1375E-07 | -2.1001E-07 |
| 11 | 4.0338 | -2.5283E-02 | -3.1823E-04 | 2.0466E-03 | -7.1105E-04 | 1.1089E-04 | -8.4185E-06 | 2.4777E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.98 | mm | 0.0239 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.15 | mm | 0.0652 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 14.2 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
