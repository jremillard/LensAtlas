# Miniature camera lens, 3 elements, 1.941 mm, f/2.44

- lens: US11366291B2/embodiment-8
- source: US11366291B2
- example: Embodiment 8, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.941
- f_number: 2.44
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.941 mm at f/2.44, with a half field
of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 1.097 | 0.632 | 1.5405 / 55.85 | 1 in the patent, element 1, asphere |
| 3 | -3.42 | 0.288 | air | 2 in the patent, asphere |
| 4 | -0.661 | 0.184 | 1.5603 / 44.86 | 3 in the patent, element 2, asphere |
| 5 | -2.457 | 0.233 | air | 4 in the patent, asphere |
| 6 | 0.778 | 0.586 | 1.6134 / 55.86 | 5 in the patent, element 3, asphere |
| 7 | 1.224 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.181 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.46995 | -1.8816E-01 | 6.4441E-01 | -4.2098E+01 | 9.7533E+02 | -1.4155E+04 | 1.2842E+05 | -7.1133E+05 |
| 3 | -21.931 | -6.6373E-01 | -6.3987E+00 | 1.3667E+02 | -1.9286E+03 | 1.7193E+04 | -9.6301E+04 | 3.2862E+05 |
| 4 | 0.24486 | -3.0568E+00 | 3.4422E+01 | -3.0149E+02 | 1.9846E+03 | -2.6038E+03 | -4.5699E+04 | 2.8843E+05 |
| 5 | 5.8746 | -4.3456E+00 | 3.7355E+01 | -2.4896E+02 | 1.339E+03 | -4.3658E+03 | 7.7474E+03 | -6.0372E+03 |
| 6 | -8.7446 | -2.0035E-01 | -5.8822E-01 | 2.3349E+00 | -3.3212E+00 | 2.0621E+00 | -6.2455E-02 | -6.328E-01 |
| 7 | -0.52082 | -3.9666E-01 | -4.8802E-02 | 5.1212E-01 | -5.9032E-01 | 3.3093E-01 | -9.5561E-02 | 9.7262E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 2.1978E+06 | -2.9041E+06 |
| 3 | -6.2504E+05 | 5.0758E+05 |
| 4 | -6.9726E+05 | 6.3106E+05 |
| 5 | -3.4781E+02 | 2.1935E+03 |
| 6 | 3.2388E-01 | -5.2529E-02 |
| 7 | 1.4177E-03 | -3.2532E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.941 | mm | 0.00776 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.4 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
