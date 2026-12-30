# Miniature camera lens, 6 elements, 4.854 mm, f/1

- lens: US11366287B2/embodiment-1
- source: US11366287B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.854
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.854 mm at f/1.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.83 | 0.849 | 1.5444 / 55.82 | element 1, asphere |
| 2 | 5.985 | 0.083 | air | asphere |
| 3 | 6.526 | 0.265 | 1.67 / 19.39 | element 2, asphere |
| 4 | 4.249 | 0.55 | air | asphere |
| 5 | 50.133 | 0.366 | 1.6153 / 25.94 | element 3, asphere |
| 6 | 2.528 | 0.06 | air | asphere |
| 7 | 2.061 | 0.3 | 1.6153 / 25.94 | element 4, asphere |
| 8 | 4.252 | 0.219 | air | asphere |
| 9 | 17.296 | 0.954 | 1.5444 / 55.82 | element 5, asphere |
| 10 | -2.046 | 0.648 | air | asphere |
| 11 | -6.837 | 0.392 | 1.5438 / 56.03 | element 6, asphere |
| 12 | 2.136 | 0.34 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.25361 | 1.1442E-03 | 2.8561E-02 | -5.941E-02 | 7.626E-02 | -5.4538E-02 | 2.0722E-02 | -3.3627E-03 |
| 2 | -2.0945 | -7.885E-02 | 7.2959E-02 | -6.3722E-02 | 6.3909E-02 | -5.1475E-02 | 2.2564E-02 | -4.0207E-03 |
| 3 | 12 | -1.0959E-01 | 8.1004E-02 | 6.0573E-03 | -3.4191E-02 | 1.0801E-02 | 4.4222E-03 | -1.8597E-03 |
| 4 | 9.8761 | -5.2966E-02 | 2.0387E-02 | 1.421E-01 | -3.0856E-01 | 3.3053E-01 | -1.8638E-01 | 4.5622E-02 |
| 5 | -10 | -1.1773E-01 | 1.6709E-01 | -3.2245E-01 | 2.9045E-01 | -1.0242E-01 | -2.2528E-02 | 1.8527E-02 |
| 6 | -7.0341 | -5.9086E-01 | 1.3567E+00 | -2.3451E+00 | 2.6282E+00 | -1.9591E+00 | 9.4346E-01 | -2.6594E-01 |
| 7 | -11.225 | -5.8931E-01 | 1.0391E+00 | -1.2914E+00 | 9.9891E-01 | -4.5828E-01 | 1.1537E-01 | -1.2529E-02 |
| 8 | -22.128 | -2.6845E-01 | 2.7517E-01 | -1.7611E-01 | 7.3571E-02 | -1.7036E-02 | 1.2619E-03 | 2.1187E-04 |
| 9 | 10 | -5.8935E-02 | 5.6076E-02 | -2.2722E-02 | -3.2061E-03 | 6.0822E-03 | -2.2948E-03 | 4.2565E-04 |
| 10 | -1.9632 | 3.9555E-02 | -1.9323E-02 | 1.6034E-02 | -9.4091E-03 | 3.5036E-03 | -8.2048E-04 | 1.1653E-04 |
| 11 | 2.0536 | -1.1508E-01 | 6.5467E-02 | -3.2517E-02 | 1.1882E-02 | -2.6815E-03 | 3.6751E-04 | -3.003E-05 |
| 12 | -12.952 | -5.0722E-02 | 1.5174E-02 | -3.3252E-03 | 2.2941E-04 | 0 | 0 | 0 |

| surface | A20 |
|---|---|
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 3.3315E-02 |
| 7 | 0 |
| 8 | -3.367E-05 |
| 9 | -4.0515E-05 |
| 10 | -9.1677E-06 |
| 11 | 1.3497E-06 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.854 | mm | 0.0194 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
