# Miniature camera lens, 3 elements, 0.87 mm, f/2.244

- lens: US12216248B2/table-7
- source: US12216248B2
- example: Embodiment 4 (Table 7), in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.87
- f_number: 2.244
- half_field_deg: 61.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Optical imaging lens
assembly". It has 3 elements and 6 aspheric surfaces. The focal length is 0.87 mm at f/2.244, with a
half field of 61.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 350 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.1652 | 0.4104 | 1.54 / 55.7 | element 1, asphere |
| 2 | 0.6997 | 0.3349 | air | asphere |
| 3 | 0.971 | 1.1171 | 1.67 / 20.4 | element 2, asphere |
| 4 | 5.9787 | 0.1 | air | asphere |
| 5 | infinity | 0.1322 | air | stop in the patent, stop |
| 6 | 4.5456 | 0.8734 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.708 | 0.1747 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.52 / 64.2 | 7 in the patent |
| 9 | infinity | 1.0768 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -34.9089 | 1.7942E-01 | -2.0241E-01 | 1.5448E-01 | -7.9812E-02 | 2.7276E-02 | -5.8813E-03 | 7.252E-04 |
| 2 | -0.6628 | 1.123E-02 | -1.3452E+00 | 1.2864E+01 | -6.044E+01 | 1.5234E+02 | -2.1546E+02 | 1.608E+02 |
| 3 | -1.4924 | -3.5729E-01 | 1.8138E+00 | -7.7225E+00 | 2.1908E+01 | -3.7008E+01 | 3.3322E+01 | -1.2183E+01 |
| 4 | 58.8315 | 4.0262E-01 | -3.9331E+00 | 4.3198E+01 | 1.7898E+02 | -6.4243E+03 | 4.472E+04 | -1.0475E+05 |
| 6 | 2.8816 | -3.6148E-01 | 8.5865E+00 | -8.5693E+01 | 5.4532E+02 | -2.034E+03 | 4.0497E+03 | -3.317E+03 |
| 7 | -0.8899 | 1.198E-01 | -2.1444E-01 | 2.002E+00 | -5.4811E+00 | 8.401E+00 | -4.0236E+00 | 0 |

| surface | A18 |
|---|---|
| 1 | -3.914E-05 |
| 2 | -4.9184E+01 |
| 3 | 0 |
| 4 | 0 |
| 6 | 0 |
| 7 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.87 | mm | 0.01 | printed | text of the example, in text.md |

## Printed but not compared

- Half of the picture diagonal: 1.6 mm.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number: calculated from the printed product of image height and F-number, 3.59 mm, and the image
  height 1.60 mm.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
