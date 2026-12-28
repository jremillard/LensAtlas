# Infrared lens, 6 elements, 3.26 mm, f/1.56

- lens: US12800881B2/embodiment-1
- source: US12800881B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 6
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 1.56
- half_field_deg: 58
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical system
comprising six lenses, image capturing unit and electronic device". It has 6 elements and 12
aspheric surfaces. The focal length is 3.26 mm at f/1.56, with a half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.9569 | 1.057 | 1.553 / 37.4 | element 1, asphere |
| 2 | 48.9091 | 2.009 | air | asphere |
| 3 | infinity | 0.198 | air | stop |
| 4 | -14.5297 | 0.772 | 1.535 / 56 | element 2, asphere |
| 5 | -4.2265 | 0.05 | air | asphere |
| 6 | -10.4979 | 0.4 | 1.616 / 23.5 | element 3, asphere |
| 7 | 26.8596 | 0.176 | air | asphere |
| 8 | 7.833 | 2.917 | 1.535 / 56 | element 4, asphere |
| 9 | 7.201 | 0.095 | air | asphere |
| 10 | 3.9016 | 2.342 | 1.526 / 56 | element 5, asphere |
| 11 | -2.6086 | -1.587 | air | asphere |
| 12 | infinity | 1.637 | air |  |
| 13 | 2.9981 | 1.112 | 1.616 / 23.5 | element 6, asphere |
| 14 | 1.7007 | 2.495 | air | asphere |
| 15 | infinity | 0.4 | 1.508 / 64.2 |  |
| 16 | infinity | 0.234 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.573279 | 3.13911E-02 | -5.20061E-03 | 8.27884E-04 | -9.44348E-05 | 7.07083E-06 | -3.04352E-07 | 5.70454E-09 |
| 2 | -90 | 3.79267E-02 | -5.74456E-03 | 2.24185E-03 | -6.88248E-04 | 1.39821E-04 | -1.1315E-05 | 0 |
| 4 | 16.844 | 5.88044E-03 | -3.30982E-03 | 1.59862E-03 | -8.60836E-04 | 0 | 0 | 0 |
| 5 | -3.5767 | -8.49313E-03 | -1.51039E-02 | 1.05897E-02 | -3.89198E-03 | 4.35054E-04 | 0 | 0 |
| 6 | -49.3345 | -2.50691E-02 | -1.37033E-02 | 1.25339E-02 | -4.31113E-03 | 5.30993E-04 | 0 | 0 |
| 7 | 70.7232 | -2.55674E-02 | 3.7121E-03 | 1.48455E-03 | -4.64659E-04 | 3.57449E-05 | 0 | 0 |
| 8 | 3.25361 | -1.88239E-02 | 4.75443E-03 | -6.34947E-04 | 4.44835E-05 | -1.29148E-06 | 0 | 0 |
| 9 | 3.03316 | -9.54161E-02 | 3.01363E-02 | -6.6183E-03 | 9.43665E-04 | -8.4586E-05 | 4.30177E-06 | -9.34609E-08 |
| 10 | -1.06075 | -8.23587E-02 | 2.63253E-02 | -5.33844E-03 | 6.96263E-04 | -5.68553E-05 | 2.61815E-06 | -5.12106E-08 |
| 11 | -0.541597 | 2.42235E-02 | -4.82514E-03 | 9.9638E-04 | -1.3716E-04 | 1.17735E-05 | -5.71229E-07 | 1.23039E-08 |
| 13 | -1.52887 | -9.43308E-03 | 1.45502E-03 | -3.4253E-04 | 4.46237E-05 | -3.99032E-06 | 2.2013E-07 | -5.07653E-09 |
| 14 | -3.26182 | -5.45363E-05 | 4.33467E-04 | -2.55787E-04 | 4.31215E-05 | -3.77684E-06 | 1.70075E-07 | -3.08661E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.08 | mm | 0.0646 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.85 | mm | 0.0868 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.2 | mm | 0.0976 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 273.72 | mm | 2.19 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.39 | mm | 0.0271 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.48 | mm | 0.0758 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
