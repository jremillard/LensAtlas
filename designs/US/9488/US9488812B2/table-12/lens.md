# Camera lens, 9 elements, -4.063 mm, f/2.8

- lens: US9488812B2/table-12
- source: US9488812B2
- example: Table 12, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -4.063
- f_number: 2.8
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens from the patent "Imaging optics". It has 9 elements and one aspheric surface. The
focal length is -4.063 mm at f/2.8, with a half field of 35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 4 | 1.5168 / 64.2 |  |
| 2 | infinity | 2.1462235 | air |  |
| 3 | 12.6001285 | 1.8618164 | 1.497 / 81.61 | element 1 |
| 4 | -2.4284901 | 0.1000558 | air |  |
| 5 | 5.1981612 | 0.8151989 | 1.72916 / 54.67 | element 2 |
| 6 | 4.0406229 | 0.1317719 | air |  |
| 7 | 6.1672123 | 0.5000621 | 1.84666 / 23.78 | element 3 |
| 8 | 2.5408776 | 0.6178767 | air |  |
| 9 | 7.0903482 | 2.0309815 | 1.72916 / 54.67 | element 4 |
| 10 | -1.0205849 | 0.0999677 | air |  |
| 11 | 2.0981862 | 0.5002233 | 1.84666 / 23.78 | element 5 |
| 12 | 0.6066385 | 0.6924815 | air |  |
| 13 | 1.8469872 | 1.5414085 | 1.834 / 37.34 | element 6 |
| 14 | -4.7293457 | 2.7002593 | air |  |
| 15 | -1.2056392 | 0.5003516 | 1.69895 / 30.05 | element 7 |
| 16 | 5.2124305 | 0.1017965 | air |  |
| 17 | 5.6816834 | 1.150607 | 1.72916 / 54.67 | element 8 |
| 18 | -2.6666111 | 0.0999953 | air |  |
| 19 | 1.8941035 | 5.6019242 | 1.497 / 81.61 | element 9 |
| 20 | -10.9930092 | 3.3309219 | air |  |
| 21 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.1735813 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A14 | A20 |
|---|---|---|---|
| 22 | 0 | 3E+00 | 1E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -4.063 | mm | 0.0163 | printed | lens table of Table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
