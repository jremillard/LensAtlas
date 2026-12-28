# Infrared lens, 5 elements, 4.21 mm, f/1.38

- lens: US11079570B2/embodiment-1
- source: US11079570B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 4.21
- f_number: 1.38
- half_field_deg: 33
- wavelength_um: 1.55
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 4.21 mm at
f/1.38, with a half field of 33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.55 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.458 | air |  |
| 2 | 2.348 | 0.778 | 1.573 / 61.2 | element 1, asphere |
| 3 | 7.643 | 0.156 | air | asphere |
| 4 | infinity | 0.236 | air | stop |
| 5 | -4.171 | 0.326 | 1.498 / 56.8 | element 2, asphere |
| 6 | -4.937 | 0.03 | air | asphere |
| 7 | 1.881 | 0.282 | 1.627 / 19.4 | element 3, asphere |
| 8 | 1.638 | 0.518 | air | asphere |
| 9 | -69.169 | 1.328 | 1.627 / 19.4 | element 4, asphere |
| 10 | -2.412 | 0.957 | air | asphere |
| 11 | 5.778 | 0.4 | 1.627 / 19.4 | element 5, asphere |
| 12 | 1.59 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.501 / 64.2 |  |
| 14 | infinity | 0.315 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.208 | 1.8811E-01 | -2.3198E-01 | 2.5167E-01 | -1.8543E-01 | 8.5644E-02 | -2.2027E-02 | 2.4205E-03 |
| 3 | -50 | -1.3744E-03 | 4.3886E-02 | -1.607E-01 | 3.0688E-01 | -3.4183E-01 | 2.3206E-01 | -9.4201E-02 |
| 5 | -6.042 | 7.5483E-02 | -1.1411E-01 | 1.0282E-01 | -5.4313E-02 | 1.3816E-02 | -1.2168E-03 | 0 |
| 6 | -9.0669 | 9.3875E-03 | 7.1419E-03 | -2.8638E-02 | 2.6753E-02 | -1.3935E-02 | 2.9707E-03 | 0 |
| 7 | -1.0427 | -1.9197E-01 | 8.3652E-02 | -5.2045E-02 | 1.3533E-02 | -7.2165E-04 | 0 | 0 |
| 8 | -2.5767 | -1.1477E-01 | 3.7198E-02 | -1.7149E-02 | 1.0403E-03 | 3.0887E-04 | 0 | 0 |
| 9 | -1 | -1.0849E-02 | 3.4905E-03 | -1.3873E-02 | 1.3342E-02 | -7.9538E-03 | 1.4853E-03 | 0 |
| 10 | -12.453 | -1.0401E-01 | 6.9914E-02 | -4.0792E-02 | 1.6226E-02 | -3.8528E-03 | 4.0694E-04 | 0 |
| 11 | -33.209 | -2.0339E-01 | 7.8335E-02 | -1.2033E-02 | -2.2658E-03 | 1.0098E-03 | -8.9626E-05 | 0 |
| 12 | -6.7918 | -9.4641E-02 | 3.6485E-02 | -8.6572E-03 | 9.9082E-04 | -5.0286E-05 | 1.332E-06 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 2.0954E-02 | -1.9513E-03 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -62.86 | mm | 0.503 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -36.55 | mm | 0.292 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
