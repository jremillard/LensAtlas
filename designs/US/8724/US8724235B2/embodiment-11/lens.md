# Miniature camera lens, 3 elements, 2.1 mm, f/2.8

- lens: US8724235B2/embodiment-11
- source: US8724235B2
- example: Embodiment 11, TABLE-US-00031 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Photographing lens system". It
has 3 elements and 6 aspheric surfaces. The focal length is 2.1 mm at f/2.8, with a half field of
33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.016 | air | stop |
| 2 | 1.46006 | 0.411 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.7071 | 0.404 | air | asphere |
| 4 | -0.43512 | 0.281 | 1.64 / 23.3 | element 2, asphere |
| 5 | -0.61359 | 0.035 | air | asphere |
| 6 | 2.98653 | 0.864 | 1.535 / 56.3 | element 3, asphere |
| 7 | 2.36934 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -13.1201 | 1.08672E-01 | -3.365E+00 | 1.08331E+01 | -4.89049E+01 | 5.88533E+00 | -3.67348E+01 | -2.02297E+01 |
| 3 | -1.65112 | -8.26106E-01 | -5.89047E-01 | 4.22252E-01 | -2.69764E+00 | 3.3589E+00 | -6.39001E+01 | -5.30938E+01 |
| 4 | -2.5175 | -1.58101E+00 | 6.9852E+00 | 3.215E+01 | -1.9136E+02 | 2.36149E+02 | 8.22089E+01 | -2.64909E+01 |
| 5 | -1.63797 | 1.00491E-01 | 5.18455E-01 | 1.06872E+01 | 2.03154E+01 | -1.72414E+02 | 2.38896E+02 | -6.21334E+01 |
| 6 | 2.33802 | -6.16755E-01 | 1.01421E+00 | -8.8215E-01 | 4.27718E-01 | -8.5262E-02 | -2.44353E-01 | 2.53656E-01 |
| 7 | 0.258739 | -4.26777E-01 | 3.2388E-01 | -2.32555E-01 | 7.99073E-02 | -2.84383E-04 | -5.99783E-03 | -7.84183E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00031 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.06 | mm | 0.0485 | printed | TABLE-US-00031 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.86 | mm | 0.335 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
